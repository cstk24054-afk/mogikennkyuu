/* Provide Declarations */
#include <stdint.h>
#include <math.h>
#ifndef __cplusplus
typedef unsigned char bool;
#endif

#ifndef _MSC_VER
#define __forceinline __attribute__((always_inline)) inline
#endif

#if defined(__GNUC__)
#define  __ATTRIBUTELIST__(x) __attribute__(x)
#else
#define  __ATTRIBUTELIST__(x)  
#endif

#ifdef _MSC_VER  /* Can only support "linkonce" vars with GCC */
#define __attribute__(X)
#endif



/* Global Declarations */

/* Types Declarations */
struct l_array_12_uint8_t;
struct l_array_5_uint8_t;

/* Function definitions */

/* Types Definitions */
struct l_array_12_uint8_t {
  uint8_t array[12];
};
struct l_array_5_uint8_t {
  uint8_t array[5];
};

/* Global Variable Declarations */
const static struct l_array_12_uint8_t _OC_str;
const static struct l_array_5_uint8_t _OC_str_OC_1;

/* Function Declarations */
int main(int argc, char ** argv) __ATTRIBUTELIST__((noinline, nothrow));
uint32_t __isoc99_scanf(void* _19, ...);
uint32_t printf(void* _20, ...);


/* Global Variable Definitions and Initialization */
static const struct l_array_12_uint8_t _OC_str = { "%lf %lf %lf" };
static const struct l_array_5_uint8_t _OC_str_OC_1 = { "%lld" };


/* LLVM Intrinsic Builtin Function Bodies */
static __forceinline double llvm_OC_ceil_OC_f64(double a) {
  double r;
  r = ceil(a);
  return r;
}


/* Function Bodies */

int main(int argc, char ** argv) {
  uint32_t _1 = (uint32_t)argc;
  void* _2 = (void*)argv;
  uint32_t _3;    /* Address-exposed local */
  uint32_t _4;    /* Address-exposed local */
  void* _5;    /* Address-exposed local */
  double _6;    /* Address-exposed local */
  double _7;    /* Address-exposed local */
  double _8;    /* Address-exposed local */
  double _9;    /* Address-exposed local */
  uint32_t _10;
  double _11;
  double _12;
  double _13;
  double _14;
  double _15;
  double _16;
  double _17;
  uint32_t _18;

  _3 = 0;
  _4 = _1;
  _5 = _2;
  _10 = __isoc99_scanf((&_OC_str), (&_6), (&_7), (&_8));
  _11 = _6;
  _12 = _8;
  _13 = llvm_OC_ceil_OC_f64((_11 / _12));
  _14 = _7;
  _15 = _8;
  _16 = llvm_OC_ceil_OC_f64((_14 / _15));
  _9 = (_13 * _16);
  _17 = _9;
  _18 = printf((&_OC_str_OC_1), (((int64_t)_17)));
  return 0;
}

