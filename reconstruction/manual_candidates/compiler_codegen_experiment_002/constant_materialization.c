/* Assembly-guided compiler experiment 002; no game-function identity. */
typedef unsigned char u8;
typedef unsigned int u32;

void test_direct(u8 *out)
{
    *out = 3;
}

void test_unsigned_literal(u8 *out)
{
    u32 value;
    value = 3U;
    *out = (u8)value;
}

void test_unsigned_cast(u8 *out)
{
    *out = (u8)(u32)3;
}

void test_const_unsigned(u8 *out)
{
    const u32 value = 3U;
    *out = (u8)value;
}

void test_word_store(u32 *out)
{
    *out = 3U;
}
