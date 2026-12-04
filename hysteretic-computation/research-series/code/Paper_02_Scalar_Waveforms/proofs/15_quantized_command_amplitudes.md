# Quantized command amplitudes

A table specifies a finite set of logical states and \(q\ge1\) ordered commands. Command \(s\) rises from zero to a designed peak \(H_s\) and falls to zero. Work in the strict separated-event common-span model with ideal real threshold coefficients. Fix full scale by requiring \(0<H_1<\cdots<H_q=1\). At precision \(b\in\mathbb Z_{\ge0}\), the allowed positive levels are
\[
G_b=\{j2^{-b}:1\le j\le2^b\}.
\]
Zero is provided separately as the baseline. Count \(n\) installed switches, \(\beta\) as the greatest number of flips on any command leg, \(d\) as the largest interaction degree, and \(h\) as the number of nonconstant threshold terms. Precision \(b\) counts the grid resolution available to the command designer. In particular, \(q\) distinct positive peaks require \(b\ge\lceil\log_2 q\rceil\).

**Theorem.** The complete Pareto frontier of \((n,\beta,d,h,b)\) is computable exactly. In particular, any joint query on upper bounds for these resources is decidable, including queries that omit some bounds.

**Proof.** Use the four-resource theorem for designed positive pulses in strict mode to compute its frontier and retrieve a rational realization of each point. For each witness, divide all its field levels, threshold coefficients and common span by its largest peak. All physical comparisons and counted resources survive this positive rescaling.

Fix one normalized witness. Form a finite list of strict inequalities involving its peaks. Include positive adjacent spacings from zero through \(H_q\), each peak's strict stability inequalities against both threshold branches, and the inequalities placing every event below the peak of its command. For a stability check use the lower branch of an on bit and the upper branch of an off bit. Let \(\eta\) be one third of the smallest gap on this list. Any peak perturbation of magnitude less than \(\eta\) preserves every listed inequality, including spacings between two moved peaks. It preserves the full traces. The same rising events win at their original fields and are followed by the same stable peak configuration. Starting from that configuration above the first falling trigger, the descent has the same winning events in the same order. Winner margins, post-event stability, and baseline checks concern fields that have stayed fixed. The output codes and all four original counts therefore stay fixed.

Choose \(b\) with \(2^{-b}<\eta\) and round each \(H_s\) down to its grid point in \(G_b\). The rounded peaks remain positive and strictly ordered. The largest peak stays at one. For \(q=1\), use \(b=0\) directly. Let \(B\) be the maximum of these sufficient precisions over the finite four-resource frontier. The rational data permit exact comparisons when computing \(B\).

Every achievable four-vector is componentwise at least one original frontier point. This follows by descending on the sum of the four nonnegative integer counts. The rounded witness for that frontier point uses at most \(B\) bits. Accordingly any feasible five-vector at \(b>B\) is dominated, even if its four counts are already optimal.

For each \(0\le b\le B\), choose \(q-1\) distinct levels below one from \(G_b\), placing them in increasing order. There are \(\binom{2^b-1}{q-1}\) assignments, with zero assignments when \(q>2^b\). For each assignment, compute the complete four-resource frontier at prescribed rational reversal levels. Adjoin \(b\) to its vectors and take the undominated members of the finite union. Discarding a four-vector at a fixed assignment is safe because its dominator there uses the same grid. This proves both claims. \(\square\)

The cutoff uses margins of exact witnesses and can be conservative. The new coordinate accounts for command height quantization with an ideal device and exact prescribed grid levels. Threshold fabrication precision, drive jitter and measurement uncertainty require separate resource definitions.

## Exact controls

The standalone replay control uses exact rational arithmetic. It starts with an interacting three-switch device for a short reset and long identity, with peaks \((21/5,7)\). It verifies all nine events at those levels, after rescaling to \((3/5,1)\), and after rounding to \((19/32,1)\) using the conservative cutoff \(b=6\). The same device also works at the one-bit peaks \((1/2,1)\). A short peak at \(3/4\) is rejected because it coincides with the next trigger. Zero bits cannot specify two distinct positive peaks.

A separate two-state table has a short identity and long reset. Its complete five-resource frontier is the single point \((1,1,0,0,1)\). The one-bit grid and one autonomous switch attain it. Distinct logical baselines require at least one switch, the reset from the other state requires a flip, and the table needs two distinct positive peaks.

Run the controls with `python3 waveform/digital_input_precision_checks.py` from the `hysteretic` directory.
