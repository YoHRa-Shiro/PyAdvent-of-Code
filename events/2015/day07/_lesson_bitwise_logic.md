
# LESSON ABOUT BITWISE LOGIC

## 1. BITWISE AND (`&`)

**Documentation:** https:#developer.mozilla.org/en-US/docs/Web/python/Reference/Operators/Bitwise_AND

### Definition
Returns a number whose binary representation has a `1` in each bit position for which the corresponding bits of both operands are `1`.

### Example
```python
a = 123      # 0000000001111011
b = 456      # 0000000111001000

a & b = 72   # 0000000001001000
```

---

## 2. BITWISE OR (`|`)

**Documentation:** https:#developer.mozilla.org/en-US/docs/Web/python/Reference/Operators/Bitwise_OR

### Definition
Returns a number whose binary representation has a `1` in each bit position for which the corresponding bits of either or both operands are `1`.

### Example
```python
a = 105      # 0000000001101001
b = 45       # 0000000000101101

a | b = 109  # 0000000001101101
```

---

## 3. BITWISE LEFT SHIFT (`<<`)

**Documentation:** https:#developer.mozilla.org/en-US/docs/Web/python/Reference/Operators/Left_shift

### Definition
Returns a number whose binary representation is the first operand shifted by a specified number of bits to the left.

Excess bits shifted off to the left are discarded, and zero bits are shifted in from the right.

### Example
```python
a = 10       # 0000000000001010
b = 3        # 0000000000000011

a << b = 80  # 0000000001010000 -- moved `1010` three positions to the left.
```

---

## 4. BITWISE RIGHT SHIFT (`>>`)

**Documentation:** https:#developer.mozilla.org/en-US/docs/Web/python/Reference/Operators/Right_shift

### Definition
Returns a number whose binary representation is the first operand shifted by a specified number of bits to the right.

Excess bits shifted off to the right are discarded, and copies of the leftmost bits are shifted in from the left, preserving the sign of the first operand.

### Example
```python
a = 13       # 0000000000001101
b = 2        # 0000000000000010

a >> b = 3   # 0000000000000011 -- Moved `1101` two positions to the right.
```

---

## 5. BITWISE NOT (`~`)

**Documentation:** https:#developer.mozilla.org/en-US/docs/Web/python/Reference/Operators/Bitwise_NOT

### Definition
Returns a number whose binary representation has a `1` in each bit position for which the corresponding bit of the operand is `0`, and a `0` otherwise.

### Example
```python
a = 13       # 0000000000001101

~a = -14     # 1111111111110010 (16-bit representation)
```
