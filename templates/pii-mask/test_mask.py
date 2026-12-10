"""离线测试：python -m pytest templates/pii-mask -q

测试里的号码全部是按算法现场生成的假号码。
"""

import mask as m


def make_id(prefix17: str) -> str:
    return prefix17 + m.ID_CHECK[sum(int(c) * w for c, w in zip(prefix17, m.ID_WEIGHTS)) % 11]


def make_card(prefix: str) -> str:
    for d in "0123456789":
        if m.luhn_ok(prefix + d):
            return prefix + d
    raise AssertionError


def failing_luhn(prefix: str) -> str:
    for d in "0123456789":
        if not m.luhn_ok(prefix + d):
            return prefix + d
    raise AssertionError


FAKE_ID = make_id("11010519900307123")
FAKE_CARD = make_card("622202020011223")
ORDER_NO = failing_luhn("2026121012345")


def test_valid_id_checks_checksum_and_birthdate():
    assert m.valid_id(FAKE_ID)
    assert not m.valid_id(FAKE_ID[:-1] + ("0" if FAKE_ID[-1] != "0" else "1"))
    assert not m.valid_id(make_id("11010519901332123"))  # 13 月不存在


def test_detect_all_kinds():
    text = f"客户张三，电话 139-1234-5678，邮箱 zhangsan@example.com，身份证 {FAKE_ID}，卡号 {FAKE_CARD}。"
    kinds = [s.kind for s in m.detect(text)]
    assert kinds == ["PHONE", "EMAIL", "ID_CN", "BANK_CARD"]


def test_order_number_failing_luhn_is_not_masked():
    assert m.detect(f"订单号 {ORDER_NO} 已发货") == []


def test_token_mode_reuses_placeholder_and_restores():
    text = "电话 13912345678，再说一遍 13912345678，备用 13700001111"
    masked, mapping = m.mask(text)
    assert masked == "电话 [PHONE_1]，再说一遍 [PHONE_1]，备用 [PHONE_2]"
    assert m.restore(masked, mapping) == text


def test_partial_mode():
    masked, mapping = m.mask(f"电话 13912345678 卡 {FAKE_CARD} 邮箱 ab@x.com", mode="partial")
    assert "139****5678" in masked
    assert FAKE_CARD[:4] + "*" * 8 + FAKE_CARD[-4:] in masked
    assert "a***@x.com" in masked
    assert mapping == {}


def test_grouped_card_and_phone_followed_by_digits():
    grouped = " ".join(FAKE_CARD[i:i + 4] for i in range(0, 16, 4))
    assert [s.kind for s in m.detect(f"卡号 {grouped}")] == ["BANK_CARD"]
    assert [s.kind for s in m.detect("电话 13912345678 12 点前联系")] == ["PHONE"]
