"""Input contract for 釉烧批次编码交接."""
from pydantic import BaseModel, ConfigDict, Field


SLUG = 'yangyang-glaze-encoding'
TITLE = '釉烧批次编码交接'
METHOD = '交叉拟合目标编码'
TEAM = '青垣陶板厂质检线'
WORKFLOW = '按烧成顺序收集釉料代号、窑位和返烧结论。稀有釉号直接取缺陷率会泄漏标签。'
DOWNSTREAM = '向下一班烧成试验交接编码字典、留折验证和未知类别回退值。'
RESOURCE = 'firing-lots'
SAMPLE_FILE = 'glaze-lots-shift07.csv'
MIN_ROWS = 35


class Observation(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True, allow_inf_nan=False, strict=True)
    id: str = Field(min_length=1, max_length=48, pattern=r"^[A-Za-z0-9._-]+$")
    glaze_code: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9._-]+$")
    kiln_zone: str = Field(min_length=1, max_length=32, pattern=r"^[A-Za-z0-9._-]+$")
    peak_c: float = Field(ge=1080, le=1360)
    rework: int = Field(ge=0, le=1)


class Parameters(BaseModel):
    model_config = ConfigDict(extra="forbid", allow_inf_nan=False, strict=True)
    prior_weight: float = Field(8, ge=1, le=30)


def normalize(rows):
    identifiers = {row["id"] for row in rows}
    if len(identifiers) != len(rows):
        raise ValueError("Observation IDs must be unique within a batch.")
    return rows
