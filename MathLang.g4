grammar MathLang;

// ----------- PARSER RULES -----------

program
    : statement+ EOF
    ;

statement
    : declaration
    | assignment
    | function
    | printStmt
    | returnStmt
    | exprStmt
    ;


// ---------- DECLARATIONS ----------

// Simple variable declaration: var x;
// Later you could extend this to 'number x = 5;' or typed vars like 'real x;'
declaration
    : 'var' ID ('=' expr)? ';'
    ;


// ---------- ASSIGNMENT / EXPRESSIONS ----------

assignment
    : ID '=' expr ';'
    ;

exprStmt
    : expr ';'
    ;

expr
    : expr ('+' | '-') term
    | term
    ;

term
    : term ('*' | '/') power
    | power
    ;

power
    : factor ('^' factor)?
    ;

factor
    : NUMBER
    | ID
    | '(' expr ')'
    | funcCall
    | derivative
    | integral
    | commonFunc
    ;


// ---------- FUNCTIONS ----------

function
    : 'func' ID '(' paramList? ')' '{' statement+ '}'
    ;

paramList
    : ID (',' ID)*
    ;

funcCall
    : ID '(' argList? ')'
    ;

argList
    : expr (',' expr)*
    ;


// ---------- PRINT & BUILTINS ----------

printStmt
    : 'print' '(' expr ')' ';'
    ;

returnStmt
    : 'return' expr? ';'
    ;


// ---------- CALCULUS EXTENSIONS ----------

// Derivative example: deriv(x^2, x)  or  d/dx(x^2)
derivative
    : ('deriv' | 'd/d') '(' expr ',' ID ')'
    ;

// Integral example: integral(x^2, x)  or  ∫(x^2, x)
integral
    : ('integral' | '∫') '(' expr ',' ID ')'
    ;


// ---------- COMMON MATH FUNCTIONS ----------

commonFunc
    : ('sin' | 'cos' | 'tan' | 'log' | 'ln' | 'sqrt' | 'abs') '(' expr ')'
    ;


// ----------- LEXER RULES -----------

ID
    : [a-zA-Z_] [a-zA-Z_0-9]*
    ;

NUMBER
    : DIGIT+ ('.' DIGIT+)?    // allows integers and floats
    ;

fragment DIGIT
    : [0-9]
    ;

WS
    : [ \t\r\n]+ -> skip
    ;

LINE_COMMENT
    : '//' ~[\r\n]* -> skip
    ;

BLOCK_COMMENT
    : '/*' .*? '*/' -> skip
    ;
