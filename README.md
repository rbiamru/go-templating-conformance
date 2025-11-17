# SIG Node Mini Job Generator

This is a simplified learning project that demonstrates how Kubernetes SIG Node
generates CI job configurations using prowgen-style templating.

## 📌 What This Mini Project Shows

- Kubernetes CI job naming convention:
  `(pull|ci)-{os}-{runtime}-{test-type}-release-{branch}`
- How prowgen uses Go templates internally
- How small variables (CRI, OS, cgroup, test-type, branch) produce many jobs
- How SIG Node avoids manually writing 200+ YAML files

## 📁 Folder Structure

sig-node-mini/
├── config/
│ └── job-config.yaml
├── templates/
│ └── job-template.yaml
├── generated/
│ └── (output files)
└── generate-jobs.py


## 🚀 Run the Generator

Install dependencies:

pip install pyyaml

yaml
Copy code

Run the generator:

python generate-jobs.py

yaml
Copy code

Generated files appear in:

generated/

lua
Copy code

Example output:

ci-cos-containerd-node-e2e-release-1.34.yaml
pull-ubuntu-crio-conformance-main.yaml
ci-ubuntu-containerd-serial-release-1.33.yaml
ci-cos-crio-feature-hugepages-main.yaml

markdown
Copy code

This mimics how prowgen generates SIG Node job configs inside Kubernetes/test-infra.

## 🎉 Next Steps (optional)

- Add OS-specific fields
- Template more fields (e.g., container images)
- Add validation for naming conventions
- Build a mini-TestGrid viewer