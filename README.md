\# Agentic AI – LinkedIn Content Automation



!\[Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)

!\[Gemini](https://img.shields.io/badge/Google\_Gemini-4285F4?style=for-the-badge\&logo=google\&logoColor=white)

!\[n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge\&logo=n8n\&logoColor=white)

!\[FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge\&logo=fastapi\&logoColor=white)

!\[AWS](https://img.shields.io/badge/AWS\_EC2-FF9900?style=for-the-badge)

!\[Slack](https://img.shields.io/badge/Slack-4A154B?style=for-the-badge\&logo=slack)

!\[LinkedIn](https://img.shields.io/badge/LinkedIn\_API-0077B5?style=for-the-badge)



\## Project Overview



An Agentic AI-powered content automation solution designed

to orchestrate LinkedIn content generation, confidence-based

approval routing, publishing integration, execution logging

and exception handling.



The solution combines a Gemini-powered Python microservice

with n8n workflow orchestration, deployed on an AWS EC2

Ubuntu instance.



FinEdge Mumbai is used as the demonstration brand for

exploring AI-driven content generation in the financial

services domain.



\## Business Problem



Manual social media content generation requires considerable

effort for ideation, drafting, formatting, review and

publication.



This project explores how AI agents and workflow automation

can streamline these activities while retaining configurable

approval controls, traceability and human oversight.



\## Key Capabilities



\- Scheduled workflow execution.

\- Brand-specific content configuration.

\- AI-powered content ideation.

\- Automated content drafting.

\- Intelligent hashtag generation.

\- REST API-based microservice integration.

\- Confidence-based approval routing.

\- Dry-run execution mode.

\- Slack-based human review notifications.

\- LinkedIn OAuth 2.0 integration.

\- LinkedIn publishing configuration.

\- Structured execution logging.

\- Automated retry and exception handling.

\- Failure notifications through Slack.



\---



\## Technology Stack



| Component | Technology |

|---|---|

| Programming Language | Python |

| Generative AI | Google Gemini |

| Agentic Processing | Ideation, Drafting and Hashtag Agents |

| REST API Framework | FastAPI |

| Application Server | Uvicorn |

| Workflow Orchestration | n8n |

| Cloud Infrastructure | AWS EC2 |

| Operating System | Ubuntu Linux |

| Human Review | Slack |

| Publishing Integration | LinkedIn API / OAuth 2.0 |

| Execution Logging | n8n Data Tables |

| Version Control | Git and GitHub |



\---



\## Solution Architecture



```mermaid

flowchart TD

&#x20;   A\[Schedule Trigger] --> B\[Brand Configuration]

&#x20;   B --> C\[Python AI Microservice]



&#x20;   subgraph AI\["Agentic AI Processing"]

&#x20;       C --> D\[Ideation Agent]

&#x20;       D --> E\[Drafting Agent]

&#x20;       E --> F\[Hashtag Agent]

&#x20;       F --> G\[Structured AI Response]

&#x20;   end



&#x20;   G --> H\[Compose Final Content]

&#x20;   H --> I{Approval Gate}



&#x20;   I -->|Confidence meets threshold and dry run disabled| J\[LinkedIn Publishing]

&#x20;   I -->|Below threshold or dry run enabled| K\[Slack Review]



&#x20;   J --> L\[Log Publishing Outcome]

&#x20;   K --> M\[Log Review Status]



&#x20;   C -->|Microservice failure| N\[Retry and Error Handling]

&#x20;   N --> O\[Log Failure]

&#x20;   O --> P\[Slack Error Alert]

```



\### n8n Workflow Overview



!\[Workflow Overview](screenshots/01-n8n-workflow-overview.webp)



\### End-to-End Workflow Execution



!\[End-to-End Dry Run](screenshots/14-end-to-end-dry-run.webp)



\---



\## Agentic AI Processing



The AI microservice implements a multi-stage content

generation pipeline.



| Agent | Responsibility |

|---|---|

| Ideation Agent | Generates relevant content ideas |

| Drafting Agent | Produces a brand-aligned LinkedIn post |

| Hashtag Agent | Generates relevant hashtags |



The microservice returns structured content containing

ideas, draft text, hashtags and a confidence score.



\### Microservice API Response



!\[Microservice Response](screenshots/02-microservice-response.webp)



\### Agent Execution Logs



!\[Agent Execution Logs](screenshots/03-agent-execution-logs.webp)



\---



\## LinkedIn Integration



The workflow includes LinkedIn OAuth 2.0 authentication

and a publishing node configured to create posts.



\### OAuth Connection



!\[LinkedIn OAuth](screenshots/04-linkedin-oauth-connection.webp)



\### Publishing Node Configuration



!\[LinkedIn Configuration](screenshots/05-linkedin-publishing-node-config.webp)



\---



\## Confidence-Based Approval Gate



The workflow evaluates the returned confidence score

against a configurable minimum threshold.



| Scenario | Expected Routing |

|---|---|

| Confidence meets threshold and dry\_run = false | Publishing branch |

| Confidence below threshold | Slack review |

| dry\_run = true | Slack review |

| Microservice failure | Failure logging and alerting |



\### Below-Threshold Test



A minimum confidence threshold of 1.0 was configured

to validate review routing for a generated score of 0.95.



!\[Low Confidence Configuration](screenshots/17-low-confidence-test-config.webp)



!\[Low Confidence Slack Review](screenshots/18-low-confidence-slack-review.webp)



\### High-Confidence Routing Test



The publishing branch was selected when the configured

approval conditions were satisfied.



The actual publishing and publishing-log nodes were

deactivated during this test to prevent unintended posting.



!\[High Confidence Routing](screenshots/19-high-confidence-routing-test.webp)



The confidence score is a workflow decision input,

not independently validated model accuracy.



\---



\## Human-in-the-Loop Review



When content requires review, the solution sends the

generated LinkedIn post to a dedicated Slack channel.



Review notifications include:



\- Brand name.

\- Generated content.

\- Confidence score.

\- Dry-run status.

\- Generation timestamp.



!\[Slack Review](screenshots/07-slack-review-notification.webp)



\---



\## Execution Logging and Auditability



The workflow records structured execution information

using n8n Data Tables.



\### Logging Fields



\- Timestamp

\- Brand

\- Generated draft

\- Final post

\- Confidence

\- Minimum confidence

\- Dry-run status

\- Execution status

\- Execution identifier

\- Error message

\- Failed node



\### Database Structure



!\[Database Schema](screenshots/08-database-schema.webp)



\### Execution Logging



!\[Database Logging](screenshots/09-database-review-logging.webp)



\### Execution History



!\[Execution History](screenshots/16-database-execution-log.webp)



\---



\## Resilience and Exception Handling



The solution incorporates configurable retry mechanisms,

failure routing, structured error logging and automated

Slack notifications.



\### Retry Configuration



The microservice request node was configured with:



\- Retry on failure.

\- Maximum 3 tries.

\- 5,000 milliseconds between tries.

\- Dedicated error output.



!\[Retry Configuration](screenshots/10-retry-error-handling-config.webp)



\### Failure Path Execution



A failed microservice request was used to validate

the exception-handling branch.



!\[Error Execution](screenshots/11-error-path-execution.webp)



\### Database Failure Logging



!\[Failure Logging](screenshots/12-database-failure-log.webp)



\### Automated Slack Error Alert



!\[Slack Error Alert](screenshots/13-slack-error-alert.webp)



\### Successful Review After Recovery



!\[Recovery Validation](screenshots/15-slack-review-after-recovery.webp)



\---



\## Testing and Validation



| Test Scenario | Observed Result |

|---|---|

| Microservice API execution | Successful |

| AI ideation, drafting and hashtag generation | Successful |

| LinkedIn OAuth connection | Successful |

| Dry-run workflow execution | Successful |

| Slack review notification | Successful |

| Below-threshold confidence routing | Successful |

| High-confidence publishing branch selection | Successful |

| Execution logging | Successful |

| Failure logging | Successful |

| Slack error notification | Successful |

| Workflow recovery | Successful |



Live LinkedIn publishing is configured but is not

demonstrated by the included high-confidence routing test.



These results represent functional prototype testing

rather than production-scale performance validation.



\---



\## Repository Structure



```text

agentic-ai-linkedin-automation/

├── README.md

├── .env.example

├── .gitignore

├── main.py

├── test\_gemini.py

├── requirements.txt

├── workflows/

├── docs/

└── screenshots/

```



\---



\## Installation and Setup



\### 1. Clone the Repository



```bash

git clone https://github.com/abhijit-hazarika/agentic-ai-linkedin-automation.git

cd agentic-ai-linkedin-automation

```



\### 2. Create a Python Virtual Environment



```bash

python3 -m venv .venv

source .venv/bin/activate

```



\### 3. Install Dependencies



```bash

pip install -r requirements.txt

```



\### 4. Configure Environment Variables



```bash

cp .env.example .env

```



Populate the local environment file with your own

valid Gemini credentials and supported model name.



```ini

GEMINI\_API\_KEY=YOUR\_GEMINI\_API\_KEY

GEMINI\_MODEL=YOUR\_GEMINI\_MODEL

```



\### 5. Start the Microservice



```bash

uvicorn main:app --host 127.0.0.1 --port 8000

```



\### 6. Validate the Service



```bash

curl http://127.0.0.1:8000/

```



\### 7. Configure n8n



\- Install n8n.

\- Import the provided workflow JSON files.

\- Configure the microservice endpoint.

\- Create the required n8n Data Table.

\- Configure Slack authentication or webhook.

\- Configure LinkedIn OAuth credentials.

\- Update instance-specific resource references.

\- Enable dry-run mode before initial testing.



\---



\## Security Considerations



\- API keys managed through environment variables.

\- Credentials excluded from version control.

\- Sanitized workflow exports.

\- Sensitive screenshot information permanently redacted.

\- LinkedIn publishing controlled through an approval gate.

\- Dry-run mode recommended for initial validation.

\- No AWS private keys included in the repository.



\---



\## Engineering Concepts Demonstrated



\- Agentic AI orchestration

\- Multi-stage AI content generation

\- REST API integration

\- Cloud-based application deployment

\- Workflow automation

\- Human-in-the-loop review

\- Confidence-based decision routing

\- Exception handling

\- Operational resilience

\- Execution auditability

\- OAuth 2.0 integration



\---



\## Future Enhancements



\- Formal human approval and rejection workflow.

\- Independent content quality evaluation.

\- AI-powered fact-checking.

\- Duplicate content detection.

\- Multi-platform social media integration.

\- Containerized deployment using Docker.

\- Centralized monitoring and observability.

\- CI/CD automation.

\- Advanced authentication and rate limiting.



\---



\## Author



\*\*Abhijit Hussain Hazarika\*\*



AVP – Digital Banking Technology |

PMP | PSM I | AWS Certified AI Practitioner



\[LinkedIn](https://www.linkedin.com/in/abhijit-hazarika01082026n) |

\[GitHub Portfolio](https://github.com/abhijit-hazarika)



\---



\## Disclaimer



This project is an independent personal learning and

engineering initiative using a demonstration brand.

It does not represent any employer's proprietary technology

or production systems.



Credentials and sensitive account information have been

excluded or redacted for portfolio publication.

