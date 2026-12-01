# ERP restore exercise and recovery objectives

[Back to portfolio](../README.md)

A fictional school ERP recovery exercise based on the types of virtualised systems, databases and backups I support. The Python tool compares measured recovery time and recoverable data loss with the exercise targets.

```sh
python3 measure.py exercise.json
```

The sample restores validated service in **38 minutes** against a 45-minute target. The recovered database is **25 minutes** behind the interruption against a 15-minute target. Overall, the exercise fails. Exit codes are 0 for pass, 1 for missed objectives or failed business validation, and 2 for invalid input.

## Exercise procedure

1. Agree on service recovery time and acceptable data loss with the service owner.
2. Restore into an isolated environment and record the transaction timestamp of the recovered data.
3. Check database consistency, test a sign-in and complete a representative ERP workflow. Record when business validation completes.
4. Compare the results against RTO and RPO. In the sample, investigate whether the backup or transaction-log schedule can meet the shorter RPO before repeating the exercise.
5. Record the owner, follow-up deadline and retest outcome.
