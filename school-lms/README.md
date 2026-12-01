# School LMS assignment workflow

[Back to portfolio](../README.md)

I built this small Python and SQLite demo around a familiar school workflow. A teacher sets an assignment, an enrolled student submits or revises their work, and the teacher can see who still needs to submit. The tests cover who can publish, submit and view the class report.

```sh
python3 lms.py
python3 -m unittest discover -s tests -v
```

The demo starts with fictional teachers and students and reports one submitted and one pending assignment. The sample runs locally in memory. Actor IDs represent identities supplied by an application layer. A hosted implementation would authenticate users before supplying those IDs.

## Deployment case study

The school system I worked on used PHP and MySQL for teacher and student portals, class materials, assignments, timetables and exams. I deployed the application with Nginx and PHP-FPM and verified an HTTP response from the application. The video service had an existing HAProxy entry point, so I evaluated a separate HTTPS listener for the ERP deployment to avoid interrupting live-class routing.

An HTTP 200 establishes that the application responds. For a release, I would also verify a teacher sign-in, a student assignment submission, database permissions and a backup restore before approving a cutover. This lab demonstrates the assignment workflow with a small standalone implementation.
