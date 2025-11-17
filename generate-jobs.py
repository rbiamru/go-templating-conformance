#!/usr/bin/env python3
import yaml
from string import Template
import os

# Load config
with open("config/job-config.yaml") as f:
    data = yaml.safe_load(f)

# Load template
with open("templates/job-template.yaml") as f:
    tmpl_str = f.read()

tmpl = Template(tmpl_str)

# Ensure output dir
os.makedirs("generated", exist_ok=True)

# Generate job files
for job in data["jobs"]:
    rendered = tmpl.substitute(job)

    filename = f"generated/{job['type']}-{job['os']}-{job['cri']}-{job['test_type']}-{job['branch']}.yaml"

    with open(filename, "w") as out:
        out.write(rendered)

print("✨ Jobs generated in ./generated/ !")
