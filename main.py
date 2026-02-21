#1 num of bits

def hammingWeight(n: int) -> int:
    count = 0
    while n != 0:
        count += n & 1
        n = n >> 1
    return count


#2 find the num of diffs

def hammingDistance(x: int, y: int) -> int:
  dif = 0
  while x != 0 or y != 0:
      dif += (x & 1) ^ (y & 1)
      x = x >> 1
      y = y >> 1
  return dif

#3 count bits of n numbers

def countBits(n: int) -> list:
    result = [0,1]
    for i in range(2, n + 1):
        bit_count = result[i>>1] + (i & 1)
        result.append(bit_count)
    return result[:n+1]

#4 is number power of 4

def isPowerOfFour(n: int) -> bool:
    while n != 1:
      if n % 4 != 0:
        return False
      n //= 4
    return True

#5 find the unpaired shoe

def find_unique(nums: list) -> int:
    result = 0

    for num in nums:
      result ^= num
    return result

#6 add two numbers without +

def add(d1, d2):
    return d1 ^ d2, d1 & d2

def ternary(b1, b2, carry):
    b3, carry1 = add(b1, b2)
    digit, carry2 = add(b3, carry)
    return digit, carry1 | carry2

def getSum(a: int, b: int) -> int:
    carry = 0
    result = 0

    for i in range(32):
        b1 = (a >> i) & 1
        b2 = (b >> i) & 1
        digit, carry = ternary(b1, b2, carry)
        result |= (digit << i)

    return result