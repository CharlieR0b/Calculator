
#!/bin/bash

echo "Running Calculator tests..."

python3 -m pytest test_calculator.py -v

if [ $? -ne 0 ]; then
    echo "Tests failed. Commit blocked!"
    exit 1
fi

echo "All tests passed. Commit allowed!"
exit 0

