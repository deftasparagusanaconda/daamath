# exceptions

in daamath, a partial function can raise one of two run-time exceptions: 

* [`undefined`](undefined): the result is not defined
* [`unrepresentable`](unrepresentable): the result is conventionally defined in mathematics but is not faithfully representable in the requested datatype

if a function is used with datatypes that it isnt defined for, the programming language shall raise compile-time exceptions. daamath shall not handle these

# examples

`div(1, 0)` is `undefined` because the answer to something divided by zero is not defined in mathematics
`b32.div(b32(1), b32(0))` is `+inf` because the answer is defined in IEEE 754




# rant

what the fuck is a function signature?? it seems to be that... values are from 

a function signature defines the datatypes that a function is defined on. in daamath, a function is overloaded to multiple signatures, and if 
