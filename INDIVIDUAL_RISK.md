# Individual Risk Log: FitnessTracker

## Task 1: Pre-Mortem

Imagine it is three months from now and the FitnessTracker deployment has been a complete disaster. These are the three reasons it failed.

### 1. Technical Risk: Database Fragility

The project failed because the application had only been tested using SQLite before being deployed to a production server with PostgreSQL. During deployment, migration 0005 failed to transfer the existing category data correctly, resulting in corrupted user records. This exposed a design smell known as Fragility, where a change in one part of the system caused unexpected problems elsewhere.

### 2. Requirement Risk: Incorrect Assumptions About User Needs

The project failed because the database required every activity to have a `distance_km` value, but users wanted to record activities such as weight training and yoga, where distance was not relevant. This requirement had not been discussed properly with the customer during development. As a result, significant changes to the database model and validation logic were needed after deployment.

### 3. Process Risk: Dependency on a Single Developer

The project failed because all development and technical knowledge depended on a single developer, creating a bus factor of one. There was no code review process, and important technical decisions were not sufficiently documented. When the developer became unavailable, nobody else had enough knowledge of the system to resolve production issues or continue development.
