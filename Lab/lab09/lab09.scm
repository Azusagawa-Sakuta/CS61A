; (define (over-or-under num1 num2) 
;    (cond 
;        ((< num1 num2) (- 1))
;        ((= num1 num2) 0    ) 
;        ((> num1 num2) 1    ) ))
(define (over-or-under num1 num2)
  (if (< num1 num2)
      (- 1)
      (if (= num1 num2)
          0
          1)))

; (define (make-adder num)
;   (define (adder inc) (+ inc num))
;   adder)
(define (make-adder num) (
    lambda (inc) (+ inc num)
))

; (define (composed f g) (
;     define (helper x) (
;         f (g x)
;     )
; ) helper )
(define (composed f g) (
    lambda (x) (f (g x))
))

(define (repeat f n) (
    define (func x n) (if (> n 0) (func (f x) (- n 1)) x)
) (lambda (x) (func x n) ))

(define (max a b)
  (if (> a b)
      a
      b))

(define (min a b)
  (if (> a b)
      b
      a))

(define (gcd a b) (
    if (= (min a b) 0) (max a b) (
        ; else
        gcd (min a b) (modulo (max a b) (min a b))
    )
))
