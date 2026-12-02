# A fifth-power counterexample for conjugate subgroups

Let $A=HK\cap KH$ for conjugate subgroups of a finite group, and put $C_A(g,h)=\mathbf{1}_A(g^{-1}h)$. A symmetric group $S_M$ has conjugate word stabilizers $H,K\le S_M$ satisfying
$$
                 \operatorname{tr}(C_A^5)<|A|^5 .
$$
This example disproves the assertion that the inequality holds for every odd exponent $2k+1$ with $k\ge1$. The construction specifies $M,H,K$ through a finite rational distribution. Its size makes direct enumeration impractical. [Original question](https://mathoverflow.net/questions/510001)

## From rectangles to the group

In a bipartite graph, index a matrix $B$ by the edges. Put $B_{(i,j),(k,l)}=1$ if both crossed edges $(i,l),(k,j)$ are present, allowing repeated vertices. A closed walk counted by $\operatorname{tr}(B^5)$ consists of five rungs and the ten crossed edges between consecutive rungs. This ten-vertex pattern is the Möbius ladder $L_5$.

For words $x,y$ of length $M$ with the same letter counts, take as edges the orbit of $(x,y)$ under simultaneous coordinate permutation. The stabilizers $H=\mathrm{Stab}(x)$, $K=\mathrm{Stab}(y)$ are conjugate. The crossed-edge condition on the orbit edges represented by $g,h$ is precisely $g^{-1}h\in HK\cap KH$. Each orbit edge has $|H\cap K|$ representatives. Thus $|A|=|H\cap K|d$ and $\operatorname{tr}(C_A^5)=|H\cap K|^5\operatorname{tr}(B^5)$, where $d$ is the constant row sum of $B$.

To specify the letter frequencies, take a symmetric rational kernel $W=\sum_zW_z\ge0$ on the ordered pairs from an alphabet of $s$ letters. Here $W_z$ includes the probability of state $z$. Use uniform averages over independent letters in
$$
 r_{ij}=\mathbb E_{k,l} W_{il}W_{kl}W_{kj},\quad
 \alpha_z=\frac{\mathbb E W_zr}{\mathbb E W_z},\quad U=\sum_z W_z/\alpha_z .
$$
Write $v$ for the density of $L_5$ with $U$ on its five rungs and $W$ on its ten other edges. Unequal rectangle counts through individual edges are the reason for the state-dependent factors $\alpha_z$.

Let $\sigma(i,j,k,l)$ be proportional to $W_{ij}W_{il}W_{kl}W_{kj}$, and let $\pi$ be its common corner marginal. It is proportional to $W_{ij}r_{ij}$. The two letter marginals of $\pi$ agree by symmetry. Take any words $x,y$ with joint frequencies $\pi$. For $M\sigma$ integral, the conditional multinomial count for completing rectangles through $(x,y)$ gives
$$
  d\ge \frac{\exp(M[H(\sigma)-H(\pi)])}{(M+1)^{s^4}},
$$
where $H$ denotes Shannon entropy with natural logarithms. Every walk counted in $\operatorname{tr}(B^5)$ projects coordinatewise into copies of the weighted ladder. Set $U^\#=U/s^2$ to convert its uniform density to an ordinary sum and $D=\exp\mathbb E_\pi\log(U^\# W^2)$. The product of the weights of the $M$ copies is $D^{5M}$ for every such walk. Restricting the sum over all copies gives $D^{5M}\operatorname{tr}(B^5)\le v^M$.

Expanding the entropy difference gives $H(\sigma)-H(\pi)+\log D=\mathbb E_\pi\log(rU/W)\ge0$. For the inequality, apply concavity of log at each edge with weights $W_z/W$, then use $\mathbb E[W_zr\log(r/\alpha_z)]\ge0$ by convexity of $x\log x$. All logarithms in expectations are taken on the positive support. Consequently
$$
       \frac{\operatorname{tr}(B^5)}{d^5}\le (M+1)^{5s^4}v^M .
$$

## A finite weighted ladder of density below one

Put $q=5^{256}$ and $N=2^{16}$. A letter is a tag in $\mathbb F_N$ together with six independent pairs consisting of a symmetric $2\times2$ matrix over $\mathbb F_q$ and a sign. Hence $s=64Nq^{18}$. In each active coordinate the edge kernel is the normalized indicator that the matrix difference has rank one and the prescribed discriminant sign. Multiply that sign by the two endpoint signs and by a tag character. Inactive coordinates contribute one. OpenAI's Sidorenko construction uses signed rank layers of finite symmetric matrices to control correlations in a bipartite graph. Here rank one in dimension two supplies the square correlations of the five-rung pattern. The group argument additionally needs the marked-square normalization and the passage to a permutation orbit. [OpenAI, *A counterexample to Sidorenko’s conjecture*, §§3–4](https://github.com/openai/math/tree/main/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026)

For one coordinate, the independent-sign model contributes $1+\prod_{e\in Q}\xi_e$ for each of the five squares $Q$, setting $\xi_e=0$ at an inactive incidence. The error in using this model is at most $10^{15}/\sqrt q$, uniformly over all activation patterns and prescribed signs. To see the origin of square parity, write a rank-one matrix as $a uu^\top$. Then $\det(a uu^\top-b vv^\top)=-ab\det(u,v)^2$. For a generic triple of row points the product of its three pair-sign factors gives the normalized count of acceptable column centers up to $24/q$. After expanding over all five triples, a row pair occurring twice contributes the four signs of the corresponding square. The proof bounds the exceptional tuples of row points and the nonconstant sign moments separately. [Finite-field counts and error estimates](finite-estimates.md)

Five ordinary signs are uniform. A sixth marker has a sign or is inactive, with a conditional distribution chosen so that its sign times an ordinary sign has mean $m=1/40$. The five resulting variables have off-diagonal second moments supported on a cycle with negative sign product. The five tag characters are $h_i(x,y)=(-1)^{\mathrm{Tr}(c_ixy)}$, where the reciprocals $1/c_i$ have just the one binary linear relation that their sum is zero. Expanding a square in the six coordinates leaves the empty label and five marker–ordinary pairs after averaging its two private edges. Fourier expansion in the tags therefore reduces the ideal $v$ to traces of fifth powers of matrices of order at most six. The multiplicity of each nonprincipal block follows by counting pairs of frequencies of a given product. Exact rational arithmetic yields $1-v_{\rm ideal}>8.70156\times10^{-38}$. [State probabilities, six-label matrices and exact rational deficit](tag-transfer.md)

At the stated $q$ the error per coordinate is below $3.403\times10^{-75}$, and an ideal coordinate density is at most 32. Telescoping six factors costs at most $\rho=6\cdot33^5\cdot10^{15}/\sqrt q$. This controls the ladder and every marked square. Each ideal $\alpha_z\ge3/4$, so the absolute error after division by the five finite marked-square factors is at most $(32+640\cdot2^{30})\rho<5.5\times10^{-55}$. In particular $v<1-10^{-38}$.

Finally let $L$ be the least common denominator of the rectangle frequencies $\sigma$ and choose $M=L(10^{40}s^4)^2$. The exponent in the walk bound is at most $5s^4\log(M+1)-10^{-38}M<0$, since $\log(M+1)\le\sqrt M$. Taking the indicated two word stabilizers in $S_M$ gives the strict group inequality. The Lean argument chooses a sufficiently large multiple of $L$ by exponential decay. The displayed choice makes that last size bound explicit.
