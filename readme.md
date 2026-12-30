# daamath

daamath is a cross-language math library specification. it is geared for scalar numerical computation, and provides various [datatypes](https://deftasparagusanaconda.github.io/daamath/datatypes), [functions](https://deftasparagusanaconda.github.io/daamath/functions), [constants](https://deftasparagusanaconda.github.io/daamath/constants). it has implementations in various programming languages: 

<table>
  <tr>
    <td>
      <a href=https://github.com/deftasparagusanaconda/daamath-python>daamath-python</a>
    </td>
    <td>
      <code>python -m pip install daamath</code>
    </td>
  </tr>
</table>
<!--
* [c](https://github.com/deftasparagusanaconda/daamath-c): `curl -sSL https://deftasparagusanaconda.github.io/daamath/install.sh | sh`
* [c++](https://github.com/deftasparagusanaconda/daamath-c++): `curl -sSL https://deftasparagusanaconda.github.io/daamath/install.sh | sh`
* [javascript](https://github.com/deftasparagusanaconda/daamath-js): `npm install daamath`
* [julia](https://github.com/deftasparagusanaconda/daamath-julia): `julia -e 'using Pkg; Pkg.add("daamath")'`
-->

# example

```python
import daamath

b64 = daamath.ieee754_binary[64]

sin = b64.sin.round_ties_even
pi = b64.collapse_ties_even(daamath.interval.archimedes_1k)

print(sin(pi))
# 1.2246467991473532e-16
```

# rules

* no implicit type conversion
* no implicit return type
* no mathematical assumptions
* no [object-oriented programming](https://en.wikipedia.org/wiki/Object-oriented_programming?wprov=sfla1)
* no [impure functions](https://en.wikipedia.org/wiki/Pure_function?wprov=sfla1)/mutation/side effects
* no keyword arguments 
* no optional arguments
* no stateful/contextual/environmental/variable behaviour 
* functions are defined mathematically, not algorithmically
* names are [snake_case](https://en.wikipedia.org/wiki/Snake_case?wprov=sfla1) and start with a letter

# influences

* set theory: datatypes as sets, functions as maps
* abstract algebra: lattices, ordering, 
* IEEE 754: floating-point datatypes
* C: `<math.h>`, 
* Python: `math`, 
* DLMF: inverse trig functions
* functional programming: pure functions

# exclusions

* no linear algebra (vectors, matrices, …): there are other better specifications like BLAS, LAPACK
* no hypercomplex algebra besides ℂ since the field of complex numbers is algebraically closed
* no geometric algebra: too specialized for general-purpose computation
* no container datatypes (aarrays, sets, dictionaries, …): they are better specified algorithmically, not numerically
* no symbolic computation: there are other better tools like sympy

# to do

* ≈ 50 / 100 math constants implemented
* document datatypes
* analyze numerically favourable formulae for complex trig functions
* explore unicode for more interesting characters
* document each function

<!--
# why?

"does integer division do floor rounding or trunc rounding?"

"why does `pow(2, 3)` return a float? i expected an int"

"why do i have to know `powf`, `pow` and `powl` in C? cant they just make one `pow`? what? `<tgmath.h>`? thats kinda obscure..."

"what?? when did this become a float??"

"i wish i could translate my math code from C to Python but it gives me different results"

"i wish i could change from 64-bit precision to 128-bit precision without having to rewrite everything"

"i wish i could do exact error-raising exact arithmetic with my fast datatypes"

"why is there no `log(num, base)`? its very annoying to have to write out `log(num) / log(base)` manually everytime"

"but `log(-1)` is defined in the complex numbers. you mean i have to use `clog` for that? `log` should be able to do that if i pass a complex number"

"why is it `log(num, base)` in python but `log(base, num)` in julia?"

"why were my calculations wrong? is `log` base 10 or base e?"

"where is `acot(x)`??? how do i make `acot` from `atan`??" 

"where is `nand(x, y)`? `not (x and y)` is so unnecessary"

"i wish this math library had the golden ratio constant"

this is very ugly to me. so i made daamath.

# features

- four sections: 
- **cross-language consistency:** daamath is designed to behave the same across languages. 
- **true functions:** faithful to the mathematics, you can define the domain, codomain, and mapping of functions. for example, an integer divided by an integer can be set to return either an integer or rational number
- **complete function sets:** hyperoperations to n=4, trigonometry in all 2 non-degenerate geometries, all non-degenerate boolean gates to arity 2, all 16 derived functions per relation, 12 rounding functions, …
- **clean namespace:** no aliases, datatype naming conventions, underscore-binding, …
- **unicode characters:** math-related unicode characters, presented in an elegant tree
- **mathematical constants:** 

# examples

lets try integer arithmetic with floats!






```python
import daamath as dm

dm.add
dm.
dm.datatypes.f128

print(dm.unicode.in)
```








```python
import daamath as dm

print(dm.greek.lower.pi, dm.tilde_tilde, dm.constants.archimedes.binary64.nearest)

```







for our python examples, first `import daamath as dm`

```python
# by default, daamath does complex arithmetic in f64:

dm.log(-5, 2)
# 4.532360141827194j
```

```python
# you can do integer arithmetic with floats
dm.context.div.codomain = dm.domains.INTEGER
dm.div(5, 2)
# CodomainViolation: div(float 5, float 2) returned float 2.5 ∉ INTEGER
```

```python
# create your own domains
NONZERO_REAL = lambda x: dm.REAL(x) and x != 0
NONZERO_REAL(1.0)
# True
NONZERO_REAL(0)
# False
```

```python
# you can do matrix arithmetic naturally:
dm.context = dm.contexts.matrix
dm.mul([1,2,3], [2,3,4])
# 20
```

you also have cool tidbits like this:

```python
dm.PI_F64 - dm.PI_F32
# 
```

```python
dm.symbols.lowercase.tau
# τ
dm.symbols.infinity + dm.symbols.not.in.right + dm.symbols.latin.doublestruck.uppercase.r
# ∞ ∉ ℝ
```
-->
<!--# rant

i originally made daamath because when i designed [gapprox], i wanted a math library that was both very functionally complete and had the same behaviour across languages. but i found that programmers made a lot of bad decisions about how to implement mathematics into code. i discovered a lot of maths along the way too. i hope daamath rewires how programmers think of maths, because its not like the real numbers are the only "real" numbers. ugh. or simply going along with IEEE's rounding without even acknowledging it. and they dont even know complex numbers exist. oh my gosh dont you know `log(-1)` exists??? youre just completely ignoring the complex domain. and `0/0` is not an error! your domain simply didnt define it. go look up what wheel algebra is. see the connection? `NaN` is just the IEEE 754 way to represent `⊥`. they just didnt realize it. most of your "errors" can be represented as either a ClosureError (the result wasnt defined in the codomain) or a RepresentationError (you disabled rounding, and the datatype couldnt represent it accurately)

dont even get me started on how left out the unicode math characters are :( everyone slobbers over latex but they dont know about the fact that you can write things like `eⁱᶿ = cos(θ) + i⋅sin(θ)` or `cosh²(θ) - sinh²(θ) = 1` or `ln(x) = logₑ(x)` or `∥z∥₂ = ²√(ℜ² + ℑ²)` entirely with unicode

ok rant done
-->

<!--
# modules

* [characters](https://deftasparagusanaconda.github.io/daamath/characters): +, −, ×, ÷, =, %, …
* [constants](https://deftasparagusanaconda.github.io/daamath/constants): π, e, φ, √2, i, γ, …
* [datatypes](https://deftasparagusanaconda.github.io/daamath/datatypes): binary64, int32, uint8, bool, complex128, decimal64, …
* [functions](https://deftasparagusanaconda.github.io/daamath/functions): sin, log, abs, pow, sqrt, round, …
-->

# rant

my favourite thing about a computer is that its deterministic. it does exactly what you tell it to do. but when the computer starts making assumptions (like the ones that programmers make), it starts behaving unpredictably. thats why everything is so explicit. assumptions break the thing that make computers computer-y. thats also why theres no random module in daamath. its an algorithmic thing, and is also (ideally) deterministic. anyway, ye

# history

this section is for myself. 

2025½–2026 i originally made daamath because when i designed [gapprox](https://github.com/deftasparagusanaconda/gapprox), i needed a math library that had a correctly canonical set of functions, and whose functions are predictable and pure and werent language-dependent. it was surprisingly hard to find a canonical set for everything. it ended up becoming a simple set of about 300 functions. 

2026–2026½ it was originally written in python. then i made it into a language-agnostic spec, and kept implementations separate. around that time, i also tried to make c and java implementations. it was too much at once. i juggled work on the spec and the impl. i learned a LOT of mathematics because of making this library. 

2026½–2027 i focus on the spec, and accumulate a lot of ideas without documenting them yet in spec. i learned more mathematics, but it was more applied than before. there was a lot of librarian work: collecting constants, studying inverse trig functions, reading the official IEEE 754, reading a LOT of wikipedia articles, et cetera. working on the implementation again was very pleasant since the spec answered a lot of architectural questions. 


