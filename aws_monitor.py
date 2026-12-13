
import boto3
from datetime import datetime, timedelta, timezone
from botocore.exceptions import BotoCoreError, ClientError

REGION = "ap-south-1"


def get_ec2_instances():

    try:
        ec2 = boto3.client("ec2", region_name=REGION)

        response = ec2.describe_instances()

        instances = []

        for reservation in response["Reservations"]:
            for instance in reservation["Instances"]:

                name = "Unnamed"

                for tag in instance.get("Tags", []):
                    if tag["Key"] == "Name":
                        name = tag["Value"]

                instances.append({
                    "instance_id": instance["InstanceId"],
                    "name": name,
                    "state": instance["State"]["Name"]
                })

        return instances

    except (BotoCoreError, ClientError) as error:
        print("AWS EC2 Error:", error)
        return None


def get_ec2_summary(instances):

    if instances is None:
        return {
            "total_instances": None,
            "running_instances": None,
            "available": False
        }

    total_instances = len(instances)

    running_instances = sum(
        1 for instance in instances
        if instance["state"] == "running"
    )

    return {
        "total_instances": total_instances,
        "running_instances": running_instances,
        "available": True
    }


def get_cpu_utilization(instance_id):

    cloudwatch = boto3.client(
        "cloudwatch",
        region_name=REGION
    )

    end_time = datetime.now(timezone.utc)
    start_time = end_time - timedelta(hours=1)

    response = cloudwatch.get_metric_statistics(
        Namespace="AWS/EC2",
        MetricName="CPUUtilization",
        Dimensions=[
            {
                "Name": "InstanceId",
                "Value": instance_id
            }
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=300,
        Statistics=["Average"]
    )

    datapoints = response["Datapoints"]

    if not datapoints:
        return None

    latest_datapoint = max(
        datapoints,
        key=lambda point: point["Timestamp"]
    )

    return round(latest_datapoint["Average"], 2)


def get_ec2_monitoring_data(instances):

    if instances is None:
        return []

    for instance in instances:

        try:
            cpu = get_cpu_utilization(instance["instance_id"])

        except (BotoCoreError, ClientError) as error:
            print("CloudWatch Error:", error)
            cpu = None

        instance["cpu_utilization"] = cpu
        instance["cpu_status"] = check_cpu_threshold(cpu)

    return instances


def check_cpu_threshold(cpu_utilization):

    if cpu_utilization is None:
        return "No data available"

    if cpu_utilization >= 80:
        return "High CPU"

    return "Normal"

