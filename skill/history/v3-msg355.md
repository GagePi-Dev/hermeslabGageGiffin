## Grades Check

### Commands

#### Command 1: Correct Row Count
```bash
sed -i '$a\' /opt/data/work/test_grades.csv
row_count=$(wc -l < /opt/data/work/test_grades.csv)
echo $row_count
```

#### Command 2: Check for Empty Score Column
```bash
awk -F',' '{if ($4 == "") print NR ": " $0}' /opt/data/work/test_grades.csv
```

#### Command 3: Check for Specific Names
```bash
awk -F',' '{if ($2 == "Alice" || $2 == "Bob") print NR ": " $0}' /opt/data/work/test_grades.csv
```