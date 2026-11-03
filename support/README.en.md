# Support record maintenance

`scope.json` holds official targets and four-platform states; `tasks.json` supplies bilingual names; `results.json` records actual executions. `upstream/lock.json` binds originals, `wheel.json` binds the published payload, and `framework.json` binds core/compat source.

Support contains the unit-test/task matrix with links to stable validation sections. `python tools/support_matrix.py --update` generates both paired pages. Host executions remain Host records; device support requires a reviewed per-node device and independent-reference protocol.

## Task granularity and priority

Flat upstream examples are separate tokenizer workflows, covering every Python example and executable notebook. Encoding and common tokenizer training precede custom components and visualization; corpora and vocabulary sizes are configurations of the same task.
