import os, json, time, subprocess

JOB_DIR = "jobs"

while True:
    jobs = os.listdir(JOB_DIR)

    for job in jobs:
        path = f"{JOB_DIR}/{job}"

        with open(path) as f:
            data = json.load(f)

        if data["status"] == "queued":
            job_id = job.replace(".json", "")
            input_file = f"uploads/{job_id}.mp3"

            data["status"] = "processing"
            data["progress"] = 10

            with open(path, "w") as f:
                json.dump(data, f)

            # DEMUCS
            subprocess.run([
                "python3", "-m", "demucs",
                "--two-stems=vocals",
                input_file
            ])

            data["progress"] = 100
            data["status"] = "done"

            with open(path, "w") as f:
                json.dump(data, f)

    time.sleep(5)