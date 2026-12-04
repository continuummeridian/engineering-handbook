# Evaluating AI features

An AI feature is not done until it has an evaluation that runs in CI.

1. **Define the job** in one sentence and the decision it supports.
2. **Build a test set** of representative inputs with expected outputs,
   including hard and adversarial cases. Version it alongside the code.
3. **Choose metrics** that match the cost of errors. Where a miss is
   dangerous (e.g. a structural defect), track recall separately and set a
   floor.
4. **Measure a simple baseline** first — rules, keyword search, or a smaller
   model. Ship the complex option only if it clearly beats the baseline.
5. **Slice the results** by meaningful groups (material, region, document
   type, user group) and look for unequal error rates.
6. **Gate releases** on no regression beyond an agreed tolerance.
7. **Monitor in use**: sample live outputs for human review and add failures
   to the test set.

Record the evaluation design in a decision record and the latest results in
the project README.
