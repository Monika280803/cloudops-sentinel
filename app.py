
from flask import Flask, render_template, request, redirect

from database import (
    create_database,
    add_incident,
    get_incidents,
    update_incident_status,
    get_active_incident_count,
    active_incident_exists
)

from activity import (
    create_activity_table,
    log_activity,
    get_activities
)

from aws_monitor import (
    get_ec2_instances,
    get_ec2_summary,
    get_ec2_monitoring_data
)


app = Flask(__name__)

# Initialize the database
create_database()
create_activity_table()


@app.route("/")
def home():

    # Fetch EC2 instances only once
    ec2_instances = get_ec2_instances()

    # Reuse the same EC2 data
    ec2_summary = get_ec2_summary(ec2_instances)

    ec2_monitoring = get_ec2_monitoring_data(ec2_instances)


    # Automatically detect high CPU incidents
    for instance in ec2_monitoring:

        if instance["cpu_status"] == "High CPU":

            description = (
                f"High CPU utilization detected on EC2 instance "
                f"{instance['name']} ({instance['instance_id']})"
            )

            if not active_incident_exists(description):

                add_incident(description, "High")

                log_activity(
                    f"Automatic incident created: {description} "
                    "(Severity: High)"
                )

    incidents = get_incidents()
    activities = get_activities()
    active_incidents = get_active_incident_count()

    return render_template(
        "index.html",
        incidents=incidents,
        activities=activities,
        active_incidents=active_incidents,
        total_instances=ec2_summary["total_instances"],
        running_instances=ec2_summary["running_instances"],
        aws_available=ec2_summary["available"],
        ec2_monitoring=ec2_monitoring
    )


@app.route("/add-incident", methods=["POST"])
def create_incident():

    description = request.form.get("description")
    severity = request.form.get("severity")

    if description and severity in ["Low", "Medium", "High"]:

        add_incident(description, severity)

        log_activity(
            f"Incident created: {description} (Severity: {severity})"
        )

    return redirect("/")


@app.route("/update-incident/<int:incident_id>", methods=["POST"])
def change_incident_status(incident_id):

    new_status = request.form.get("status")

    if new_status in ["Open", "Acknowledged", "Resolved"]:

        update_incident_status(incident_id, new_status)

        log_activity(
            f"Incident #{incident_id} status changed to {new_status}"
        )

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
