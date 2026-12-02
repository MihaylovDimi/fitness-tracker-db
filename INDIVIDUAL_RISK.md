# Individual Risk Log: FitnessTracker

## Task 1: Pre-Mortem

Imagine it is three months from now and the FitnessTracker deployment has been a complete disaster. These are the three reasons it failed.

### 1. Technical Risk: Database Fragility

The project failed because the application had only been tested using SQLite before being deployed to a production server with PostgreSQL. During deployment, migration 0005 failed to transfer the existing category data correctly, resulting in corrupted user records. This exposed a design smell known as Fragility, where a change in one part of the system caused unexpected problems elsewhere.

### 2. Requirement Risk: Incorrect Assumptions About User Needs

The project failed because the database required every activity to have a `distance_km` value, but users wanted to record activities such as weight training and yoga, where distance was not relevant. This requirement had not been discussed properly with the customer during development. As a result, significant changes to the database model and validation logic were needed after deployment.

### 3. Process Risk: Dependency on a Single Developer

The project failed because all development and technical knowledge depended on a single developer, creating a bus factor of one. There was no code review process, and important technical decisions were not sufficiently documented. When the developer became unavailable, nobody else had enough knowledge of the system to resolve production issues or continue development.

## Task 2: Risk Management Table

Scoring: Low = 1, Medium = 2, High = 3. Priority score = Impact × Probability.

| # | Risk Description | Category | Impact | Probability | Priority score |
|---|------------------|----------|--------|-------------|----------------|
| 1 | Migrations and the data migration (0005) were only tested with SQLite and fail on PostgreSQL, corrupting user records (Fragility) | Technical | High | High | 9 |
| 2 | The required `distance_km` field does not fit activities such as yoga or weight training, so the model must be reworked after release | Requirement | Medium | High | 6 |
| 3 | All knowledge depends on one developer with no code review, so work stops if that person is unavailable | Process | High | Medium | 6 |

Risk 1 has the highest priority score, so it is turned into a mitigation story in Task 3.

### Justification: Rigidity as a High-Impact Technical Risk

Rigidity is a high-impact technical risk because Agile development depends on the ability to respond to changing requirements. When a design is difficult to change, even a small customer request can require changes across several parts of the system. For example, if `distance_km` were hardcoded throughout FitnessTracker, adding activities such as yoga without a distance would require changes in multiple places. This would make development estimates less reliable and increase technical debt. Over time, the team might start avoiding or delaying changes, which goes against Agile Principle 2: "Welcome changing requirements, even late in development." It could also slow down development and lead to overtime, making it difficult to maintain a sustainable pace.

## Task 3: Mitigation Story

### User Story

> As a developer, I want to perform a timeboxed Technical Spike to test all database migrations on PostgreSQL using realistic sample data, so that I can reduce the risk of data corruption during production deployment.

### Acceptance Criteria

- **AC1: Database compatibility.** All seven migrations must run successfully on an empty PostgreSQL database without errors.
- **AC2: Data integrity.** Migration 0005 must correctly associate at least 100 sample activity records, including Running, Cycling and Swimming, with their corresponding activity types. No records should be lost or left without an activity type.
- **AC3: Rollback.** Rolling back to migration 0003 must restore the original text category for every activity without losing any activity records.
- **AC4: Continuous Integration.** The CI pipeline must run all existing unit tests against PostgreSQL, with all tests passing.
- **AC5: Timeboxing and documentation.** The Technical Spike must be limited to one working day, completed in a separate branch named `risk-mitigation-spike`, and its results and any identified issues must be documented.

### Risk-Adjusted Backlog

The backlog combines customer features with risk mitigation tasks, so that risk work is planned like any other item.

| Rank | Backlog item | Type | Addresses |
|------|--------------|------|-----------|
| 1 | Technical Spike: test all migrations on PostgreSQL with realistic data (story above) | Risk Reduction | Risk 1 |
| 2 | As a user, I want to log a workout without a distance, so that I can record activities

## Task 4: Technical Debt and Latent Risk

### Code Evidence

I identified technical debt in `fitness_tracker/settings.py`, where the `SECRET_KEY` is hardcoded, `DEBUG` is set to `True`, and `ALLOWED_HOSTS` is empty. During Week 10, I also excluded long lines in this file from flake8 checks instead of correcting them. This goes against the Boy Scout Rule because I left the existing problems unresolved.

Although these settings have not caused problems in Codespaces, they represent a latent security risk. The repository is public, so the key is already exposed. If the application were deployed with these settings, the exposed key and debugging information could create security vulnerabilities. Fixing these issues under pressure could lead to overtime and developer burnout.

### Proposed Refactoring

I would refactor the settings file by reading `SECRET_KEY` and `DEBUG` from environment variables, with debugging disabled by default. I would also replace the exposed key, configure `ALLOWED_HOSTS` for the production server and correct the existing formatting issues.

## Task 5: Spiral Model vs Agile

The Spiral Model (Boehm, 1988) manages risk through a dedicated risk assessment phase within each development cycle, which can involve extensive planning and documentation. In contrast, Agile manages risks continuously through short iterations, daily stand-ups, retrospectives and a risk-adjusted backlog. In the FitnessTracker project, requirements changed regularly, including the introduction of calories, categories and a separate activity type table. I believe Agile is more suitable for this project because it allows the team to identify and address new risks as requirements change, rather than waiting for the next formal risk assessment.

## Reflection Questions

### 1. How does treating risk mitigation as a backlog item help the team maintain a Sustainable Pace?

Adding risk mitigation to the backlog makes the work visible and allows the team to include it in its planned capacity. In my Risk-Adjusted Backlog, I placed the PostgreSQL Technical Spike as the highest-priority item because database failure could have serious consequences. Ignoring risks to deliver more features today can create additional work in the future, which the lecture describes as "borrowing tomorrow's energy to get a bit more done today". By limiting the spike to one working day, I can investigate the risk without spending unnecessary time on it. This approach helps reduce technical debt, unexpected problems and overtime.

### 2. Why is a "Technical Spike" often the best way to handle high-uncertainty risks in Agile?

A technical spike lets developers investigate a problem before committing to a solution or making an unreliable estimate. In my FitnessTracker project, I do not yet know whether migration 0005 will work correctly on PostgreSQL. A one-day spike would let me test this without risking real user data. The main purpose of the spike is to gain knowledge rather than produce finished code. Even if the experiment fails, the time spent investigating is limited. The results would help me make more accurate estimates and divide the work into smaller tasks. This follows the idea from the lecture: "Don't guess; spike it".

Sources: Week 11 lecture slides; Boehm (1988); Martin (2013); Beck et al. (2001).
