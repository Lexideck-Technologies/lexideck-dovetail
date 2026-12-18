# Decision-rule checks

Used at Step 4, before the run.

**The decision rule must be able to come out the other way.** Name the dataset that would violate the pre-registered rule. If you cannot, the rule describes your design, and meeting it tells you nothing.

Then run all four checks.

1. **Aggregation trap.** Ternary verdicts summed over few seats give small integers, so a rule requiring between-group spread above within-group spread needs every group member on one value. At three members and a two-value range that is near-unreachable, so almost any data passes.
2. **Detectable separation.** State in advance what separation the design can detect; set run count from that, not cost. If the answer is "none at this n," report the run as descriptive.
3. **Resolution.** One `drawbackClass` per item censors magnitude (one defect scores like four) and erases the seats' ordering. Carry a defect count with the class, or every class that fired.
4. **Ceiling.** Check for ceiling first: a metric perfect on an untreated control discriminates nothing.
