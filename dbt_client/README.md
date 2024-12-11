# DBT Client for data transformation

## Installation

```
pip install dbt-core dbt-postgres dbt-clickhouse
```

**Set the env var**
```
dbt run --vars '{"POSTGRES_PASSWORD" : "your_password"}'
```

**Test connexion**
```
dbt debug
```

### Using the starter project

Try running the following commands:
- dbt run
- dbt test