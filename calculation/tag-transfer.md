# A five-label negative fifth moment in the rectangle-parity limit

Fix a tag field \(F=\mathbb F_{2^{16}}\), write \(N=|F|\), and put \(h_c(x,y)=(-1)^{\operatorname{Tr}_{F/\mathbb F_2}(cxy)}\). Choose four linearly independent \(d_1,\ldots,d_4\) over \(\mathbb F_2\), put \(d_5=d_1+\cdots+d_4\), and \(c_i=d_i^{-1}\). There are six independent rank-layer coordinates, indexed by a marker 0 and ordinary bits 1 through 5. Give bit 0 tag twist 1 and bit i twist \(h_{c_i}\). Tags on each side are uniform and independent. In the finite realization the matrices have order two over the field of \(5^{256}\) elements. Since \(-1\) is a square there, opposite matrix differences have the same rank sign.

The edge-state distribution draws a uniformly random ordinary sign vector \(s\in\{\pm1\}^5\). Put
\[
 C(s)=s_1s_2+s_2s_3+s_3s_4+s_4s_5-s_5s_1,\quad \eta=1/2,\quad \epsilon=1/10,\quad \delta=1/20.
\]
Conditional on \(s\), the probability of an active marker of sign \(t\in\{\pm1\}\) is \(\eta(1+\epsilon C(s)+t\delta\sum_i s_i)/2\). The probability of an inactive marker is the complement. All ordinary bits are active with signs \(s_i\). The displayed factors are nonnegative and conditional probabilities sum to 1. At each active bit use the normalized rank-layer kernel associated with its sign times its tag twist. Conditional kernels are multiplied over the active coordinates. Denote the probability-weighted contribution of state \(z\) to the base kernel by \(W(z)\), and their sum by \(W\).

Write \(u_S(z)=\mathbf{1}_{S\subseteq A(z)}\prod_{j\in S}\xi_j\). Let \(m_S=\mathbb E u_S\). Uniformity of the five signs and character orthogonality give \(m_\varnothing=1\), \(m_{a_i}=\eta\delta=m=1/40\) for \(a_i=\{0,i\}\), and all other means zero. At the six relevant labels write \(u_0=1\) and \(u_i=\mathbf{1}_{0\in A}t s_i\). The off-diagonal entries among \(i,j>0\) of the unadjusted matrix \(\mathbb E u_i u_j\) are the prescribed signed five-cycle times \(\eta\epsilon\).

Assume the rank-layer limit for every marked-active subpattern of \(L_5\), the bipartite ten-vertex Möbius ladder. In this limit each common point-pair repeated in two faces gives one optional parity factor at each coordinate, i.e. square parity \(1+\prod\xi\) when all four corners are active. Pairs occurring once integrate to 1. Expansion chooses a subset label on each square and a sign character per corner. The five squares form a cycle. Each rung is shared by two squares and each of the ten side edges belongs to one square. The four-cycle is itself a subpattern.

For finite kernel parameters let \(r_e=(WW^\top W)_e\), products taken with the probability measures. Define \(\alpha_z=\int W_e(z)r_e/\int W_e(z)\) and \(U=\sum_z W(z)/\alpha_z\). The normalized rank kernel has mean one, so \(\int W(z)=\Pr(z)\). From the marked four-cycle expansion and orthogonality of the twists, the limiting values are
\[
 \alpha_z\longrightarrow 1+\frac{m^3}{N}\sum_{i=1}^5u_i(z).
\]
Indeed, for label \(a_i\) the three unmarked corner means give \(m^3\), and the four tag twists average to \(N^{-1}\) since the product is \(h_{c_i}(x-x',y-y')\). This also holds conditional on the tags of the marked rung, by translation. In particular all limits are positive.

Define the rational matrix
\[
 G_{ab}=\mathbb E\left[\frac{u_a(z)u_b(z)}{1+(m^3/N)\sum_i u_i(z)}\right],\qquad 0\le a,b\le5,
\]
and write \(G_*\) for its principal 5 by 5 submatrix on the nonzero labels. Once labels are chosen around the cycle, each rung contributes the appropriate \(G_{ab}\) times its two tag twists. Only the six indicated labels survive because each square also has two private sides. Group the four twists belonging to each square. The resulting convolution on pairs of tags for a nonempty label \(a_i\) has kernel \(m^2h_{c_i}(x-x',y-y')\). Its normalized eigenvalue on the additive frequency \((u,v)\) is \((m^2/N)(-1)^{\operatorname{Tr}(d_iuv)}\), by summing over one of the two field variables first. For the empty label the convolution eigenvalue is 1 on the principal frequency and 0 elsewhere. Thus the limiting density with \(U\) on rungs and \(W\) on sides is the sum over tag frequencies of the traces of five powers of these six-label transfer blocks.

Put \(b=m^2/N\). The principal block contributes \(\operatorname{tr}((G\operatorname{diag}(1,b,b,b,b,b))^5)\). The sign-vector map \(w\mapsto((-1)^{\operatorname{Tr}(d_iw)})_{i=1}^5\) has fibers of size \(N/16\), indexed by the vectors of even parity. Each \(w\ne0\) has \(N-1\) representations as a product \(uv\) and 0 has \(2N-1\). After removing the principal frequency, a sign vector \(\sigma\) contributes
\[
 \left[\frac{N(N-1)}{16}+(N-1)\mathbf{1}_{\sigma=(1,1,1,1,1)}\right]
 \operatorname{tr}\left((G_*\operatorname{diag}(b\sigma_i))^5\right).
\]
The exact sum is strictly below one. Evaluation in [limit.py](limit.py) has difference
\[
-334001144577933774282351207620311059395338224351411901072179438501782690534844982396746093714494036571719216795876750909194337436770242474411210513521903153698079828818192080348958365192971978699329074964923322670842981909235570139194637621
\]
divided by
\[
3838403260375660553519691784520417537034518137650449959184467108869793578765851852592057542480692725633494406924981141657088053058723739060401385591774898987225739153387197991922531246721447677579540182027169557561207065907974398745733275783218899515675827576651406477762299232.
\]
No limit in tag size is used.

The coarse normalization gives a necessary inequality for the conjecture. For a finite symmetric base kernel, form its probability on ordered rectangles proportional to the product of the four base kernel values. Its common corner marginal \(\pi_e\) is proportional to \(W_e r_e\). Applying the empirical-distribution lift to this law gives the lower bound \(\exp(p\mathbb E_\pi\log(r_e U_e/W_e))\) on the colored ladder density if the asserted group inequality holds. This bound is at least 1. Indeed, concavity of log gives \(\log(U_e/W_e)\ge\sum_z(W_e(z)/W_e)\log(1/\alpha_z)\). For each \(z\), convexity of \(x\log x\) gives \(\int W_e(z)r_e\log(r_e/\alpha_z)\ge0\). Zero-weight entries can be omitted. All measures in the construction are finite and rational, so the empirical lift can use integer multiples of a common denominator for the rectangle law.
