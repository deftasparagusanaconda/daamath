# constants

<!--
in $\text{mathematics}$, a constant is manipulated symbolically, and we use its exact value. for example, $\mathrm π = 3.141592653589793238462643383279502884197169399375…$

in `programming`, a constants is manipulated numerically, and we use its approximate value. for example, `math.pi` in python is <code><span style="color: var(--dm-green)">3.141592653589793</span><span style="color: var(--dm-red)">115997963468544185161590576171875</span></code>

<!--we cannot pretend that an approximation is the exact value. this is clear from how $\sin(\mathrm π) = 0$ but `math.sin(math.pi)` in python is <code><span style="color: var(--dm-green)">0.000000000000000</span><span style="color: var(--dm-red)">122464679914735320717376402945839660462569212467758006379625612680683843791484832763671875</span></code> so we store constants as approximations.-->
<!--
there are a few differences:

| constant in $\text{mathematics}$ | constant in `programming` | solution |
| - | - | - |
| written as single letter | written as identifier |  |
| value is exact | value is approximate |  |
-->

we have ≈100 constants up to 1,000,000 significant decimal digits:

| name | eponyms | formula | decimal | notes |
| ---- | ------- | ------- | ------- | ----- |
{{ math_constants() }}

* the [🇳🇴 Viggo Brun](https://no.wikipedia.org/wiki/Viggo_Brun) constant $\href{https://en.wikipedia.org/wiki/Brun%27s_theorem}{\mathrm B_2} := \left.\displaystyle\sum \left(\dfrac{1}{\class{dm-magenta}{p}} + \dfrac{1}{\class{dm-yellow}{q}}\right)\;\right\vert\;\href{https://no.wikipedia.org/wiki/Tvillingprimtall}{\begin{aligned} &\class{dm-magenta}{p}, \class{dm-yellow}{q} \in \mathbb P \\ &\class{dm-magenta}{p} + 2 = \class{dm-yellow}{q} \end{aligned}}$ ≈ [1.902160583104…](https://oeis.org/A065421) is excluded because we do not know enough digits yet.
<!--* constants like 0, 1, -1, 2, ½ are not stored since their construction is trivial--><!-- i excluded this because its stating the obvious -->

# implementation

a datatype approximates a constant $\class{dm-yellow}{c} = \class{dm-cyan}{s} ⋅ 10^{\class{dm-magenta}{e}}$ correctly up to $\class{dm-green}{n}−1$ decimal digits if it rounds both bounds of the interval $\begin{aligned}\lbrack \class{dm-yellow}{c}, \class{dm-yellow}{c} + 10^{\class{dm-magenta}{e}-\class{dm-green}{n}}) \text{ if } \class{dm-cyan}{s} > 0 \\ (\class{dm-yellow}{c} - 10^{\class{dm-magenta}{e}-\class{dm-green}{n}}, \class{dm-yellow}{c}\rbrack \text{ if } \class{dm-cyan}{s} < 0 \end{aligned}$ to the same value. 

an implementation should not provide a constant as a decimal string, because the count of digits would be arbitrary

you ^^cannot^^ use an approximation get another approximation, like casting a binary64 constant to binary32 because [double rounding error](https://www.exploringbinary.com/double-rounding-errors-in-floating-point-conversions/) can occur

# sources

- [Wikipedia](https://en.wikipedia.org/wiki/List_of_mathematical_constants) 
- [MathWorld](https://mathworld.wolfram.com/)
- [numberworld](https://www.numberworld.org/constants.html)
- [FLINT](https://flintlib.org/)
- [mpmath](https://mpmath.org/)

<!--# constants

a constant is something whose value doesnt depend on anything and doesnt change unless the universe changes. under this definition, daamath has a few kinds of constants:

# rational approximations

an irrational constant may be stored as a rational approximation:

- each constant has 5 [IEEE 754] basic formats: [f32], [f64], [f128], [d64], [d128]
- each format has 2 residuals: the [nearest_even]-rounded value and the error of that rounded value
- each residual has 3 integers: significand, radix, exponent

the advantages of this are:

- the approximation is explicit, and not implicit in machine/language datatype
- a box (lower, upper) or a ball (centre, radius) interval can be constructed
- the constant can be easily hydrated into a float/fraction/string/int/interval/…

for convenience, an implementation may also store hydrated versions of the integer triple

the following irrational constants are approximated:

# examples

```
# get τ as an f32 approximation in the float datatype

TAU = dm.hartl.binary16.nearest.float
```

```
# create e as a box interval of f64

E = dm.euler_bernoulli.binary64.nearest
residual = dm.euler_bernoulli.binary64.residual
E = (dm.pred(E), E) if residual < 0 else (E, dm.succ(E))
```

```
# create e as a ball interval of f32

E = (dm.euler_bernoulli.binary32.nearest.float, abs(dm.euler_bernoulli.binary32.residual.float))
```

<!--
# notes

the rational approximations are stored as three integers. this is actually slightly redundant because rationals only need two integers (or three natural numbers!). but storing two ginormous integers is less efficient than the three handle-able integers because they match the structure of the float datatypes better.

# rant

`DIV_X_Y` seemed like a good idea until i realized the space blows up and i have to start making arbitrary decisions on where to stop. this is bad. daamath shouldnt make assumptions unless they are mathematically sound and clear. if you want `DIV_1_PI`, make it yourself: `div(1, pi)` or `minv(pi)`

# naming

constants should not be written in uppercase. if constants should be immutable during runtime, that should be enforced by a guard, not by its name. 
[f16]: https://en.wikipedia.org/wiki/Half-precision_floating-point_format
[f32]: https://en.wikipedia.org/wiki/Single-precision_floating-point_format
[f64]: https://en.wikipedia.org/wiki/Double-precision_floating-point_format
[f128]: https://en.wikipedia.org/wiki/Quadruple-precision_floating-point_format
[f256]: https://en.wikipedia.org/wiki/Octuple-precision_floating-point_format
[d32]: https://en.wikipedia.org/wiki/Decimal32_floating-point_format
[d64]: https://en.wikipedia.org/wiki/Decimal64_floating-point_format
[d128]: https://en.wikipedia.org/wiki/Decimal128_floating-point_format
[IEEE 754]: https://en.wikipedia.org/wiki/IEEE_754
[τ]: https://en.wikipedia.org/wiki/Tau
-->
<!--
```
--8<-- "py files/generate math constants.py"
```
-->
{{ yaml_source(page) }}
