from pydantic import BaseModel, Field
from enum import Enum


class ContractEnum(str, Enum):
    MONTH_TO_MONTH = "Month-to-month"
    ONE_YEAR = "One year"
    TWO_YEAR = "Two year"


class PaymentMethodEnum(str, Enum):
    ELECTRONIC_CHECK = "Electronic check"
    MAILED_CHECK = "Mailed check"
    BANK_TRANSFER_AUTOMATIC = "Bank transfer (automatic)"
    CREDIT_CARD_AUTOMATIC = "Credit card (automatic)"


class GenderEnum(str, Enum):
    MALE = "Male"
    FEMALE = "Female"


class YesNoEnum(str, Enum):
    YES = "Yes"
    NO = "No"


class PhoneDependantBoolEnum(str, Enum):
    YES = "Yes"
    NO = "No"
    NO_PHONE_SERVICE = "No phone service"


class InternetServiceEnum(str, Enum):
    DSL = "DSL"
    FIBER_OPTIC = "Fiber optic"
    NO = "No"


class InternetDependantBoolEnum(str, Enum):
    YES = "Yes"
    NO = "No"
    NO_INTERNET_SERVICE = "No internet service"


# Descrições extraidas de https://www.kaggle.com/datasets/blastchar/telco-customer-churn
class CustomerChurn(BaseModel):
    # Campos obrigatorios
    tenure: int = Field(description="Number of months the customer has stayed with the company")
    contract: ContractEnum = Field(description="The contract term of the customer (Month-to-month, One year, Two year)")
    payment_method: PaymentMethodEnum = Field(description="The customer’s payment method (Electronic check, Mailed check, Bank transfer (automatic), Credit card (automatic))")
    monthly_charges: float = Field(description="The amount charged to the customer monthly")

    # Campos opcionais
    gender: GenderEnum | None = Field(default=None, description="Whether the customer is a male or a female")
    senior_citizen: bool | None = Field(default=None, description="Whether the customer is a senior citizen or not (1, 0)")
    partner: YesNoEnum | None = Field(default=None, description="Whether the customer has a partner or not (Yes, No)")
    dependents: YesNoEnum | None = Field(default=None, description="Whether the customer has dependents or not (Yes, No)")
    phone_service: YesNoEnum | None = Field(default=None, description="Whether the customer has a phone service or not (Yes, No)")
    multiple_lines: PhoneDependantBoolEnum | None = Field(default=None, description="Whether the customer has multiple lines or not (Yes, No, No phone service)")
    internet_service: InternetServiceEnum | None = Field(default=None, description="Customer’s internet service provider (DSL, Fiber optic, No)")
    online_security: InternetDependantBoolEnum | None = Field(default=None, description="Whether the customer has online security or not (Yes, No, No internet service)")
    online_backup: InternetDependantBoolEnum | None = Field(default=None, description="Whether the customer has online backup or not (Yes, No, No internet service)")
    device_protection: InternetDependantBoolEnum | None = Field(default=None, description="Whether the customer has device protection or not (Yes, No, No internet service)")
    tech_support: InternetDependantBoolEnum | None = Field(default=None, description="Whether the customer has tech support or not (Yes, No, No internet service)")
    streaming_tv: InternetDependantBoolEnum | None = Field(default=None, description="Whether the customer has streaming TV or not (Yes, No, No internet service)")
    streaming_movies: InternetDependantBoolEnum | None = Field(default=None, description="Whether the customer has streaming movies or not (Yes, No, No internet service)")
    paperless_billing: YesNoEnum | None = Field(default=None, description="Whether the customer has paperless billing or not (Yes, No)")
    total_charges: float | None = Field(default=None, description="The total amount charged to the customer")