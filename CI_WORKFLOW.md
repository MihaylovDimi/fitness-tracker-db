# CI Workflow: FitnessTracker

## What happens when the build agent receives the code

When I push my code to GitHub, GitHub Actions creates a new virtual Ubuntu machine called a build agent, and `actions/checkout@v4` downloads the repository onto it. The agent sets up Python 3.12 and installs Django and the other dependencies from `requirements.txt`. The command `python manage.py test` creates a temporary database, applies all seven migrations from scratch and runs the four unit tests, and then `flake8` checks the code against PEP 8 coding standards. If any step fails, the workflow turns red and the remaining steps are skipped, while a green result means that every step has passed. In both cases, the virtual machine is removed when the workflow finishes.

## Week 10 Reflection

### 1. How does having a CI "backstop" support the Agile Principle of maintaining a Sustainable Pace indefinitely?

During today's exercise, I deliberately introduced an error that caused a test to fail with `AssertionError: 1 != 2`. The CI pipeline detected the problem within about a minute of pushing the code to GitHub. This showed me how useful automated testing can be because developers do not need to run tests manually after every change. Finding errors early makes them easier and quicker to fix, rather than allowing problems to accumulate and cause overtime before a deadline. As mentioned in the lecture, "high quality is the key to high speed". Having this backstop gives developers more confidence to make changes and helps maintain a sustainable working pace.

### 2. What would you improve about your pipeline if you were moving from Continuous Integration to Continuous Deployment?

If I were deploying FitnessTracker to a live server, I would first add a separate deployment job that only runs when `build-and-test` passes on the `main` branch. I would improve security by storing the `SECRET_KEY` in GitHub Secrets instead of `settings.py` and setting `DEBUG` to `False`. I would also replace SQLite with PostgreSQL and configure the pipeline to apply database migrations automatically during deployment. Finally, I would introduce a rollback plan so that the previous working version could be restored if deployment failed. The reversible database migrations from Week 9 would help support this approach, although database backups would also be necessary.
