# 신용 카드

<credit_card_number> ::= <visa_number> | <mc_number> | <amex_number>
<visa_number> ::= "4" <digit>{12,15}
<mc_number> ::= ("51".."55" <digit>{14}) | ("2221".."2720" <digit>{12})
<amex_number> ::= "34" <digit>{13} | "37" <digit>{13}
<digit> ::= "0" | "1" | "2" | "3" | "4" | "5" | "6" | "7" | "8" | "9"



class CreditCard(BaseModel):
    number: str

    @field_validator('number')
    @classmethod
    def validate_number(cls, value: str) -> str:
        value = value.replace(" ", "").replace("-", "")
        if not value.isdigit():
            raise ValueError("신용카드 번호는 숫자로만 구성되어야 합니다.")

        length = len(value)
        first_digit = value[0]
        first_two_digits = value[:2]
        first_four_digits = value[:4]
        first_siz_digits = value[:6]

        # 비자
        if first_digit == '4' and (length == 13 or length == 16):
            return value

        # 마스터카드
        if (first_two_digits in ('51', '52', '53', '54', '55') or
            2221 <= int(first_four_digits) <= 2720) and length == 16:
            return value

        # 아메리칸 익스프레스
        if first_two_digits in ('34', '37') and length == 15:
            return value

        raise ValueError("유효하지 않은 신용카드 번호 형식입니다.")