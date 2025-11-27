# EC2 Random Name Generator (Python)

A Python-based tool that generates unique, department-approved EC2 instance names for a shared AWS environment.

---

## Purpose

Multiple teams share an AWS account. To avoid confusion, this script enforces a standardized naming convention and restricts usage to approved departments.

---

## Features

- User inputs number of EC2 names to generate  
- Validates numeric input  
- Department restriction: Marketing, Accounting, FinOps  
- Case-insensitive department handling  
- Unique names using random letters and digits  
- All logic wrapped in `generate_ec2_names()`  

---

## How to Run

From the project root:

```bash
python3 ec2_name_generator.py

You will be prompted for:

Number of EC2 names

Department (Marketing, Accounting, FinOps)

Valid output example:
FinOps-ec2-a9f3kz
FinOps-ec2-43b190
FinOps-ec2-z81kmd

Invalid department example:
This EC2 name generator is only for the Marketing, Accounting, or FinOps departments.

Project Structure
ec2-name-generator/
├── ec2_name_generator.py
├── README.md
└── validation-screenshots/

Validation Screenshots

Saved in validation-screenshots/:

01-vscode-ec2-name-generator-script.png

02-terminal-basic-output-sales-marketing.png

03-vscode-department-validation-update.png

04-terminal-invalid-sales-then-finops.png

Conflict & Resolution

Issue: NameError: ALLOWED_DEPARTMENTS is not defined
Cause: Dictionary was placed below the code that referenced it.
Resolution: Moved ALLOWED_DEPARTMENTS to the top of the script (below imports).
