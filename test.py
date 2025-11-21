from trafilatura import extract, baseline
from bs4 import BeautifulSoup
from markdownify import markdownify as md

html = """
<p> </p><table border=\"1\" cellpadding=\"1\" cellspacing=\"1\" class=\"docs-table\" style=\"border-collapse:collapse;width:100%;\">\n\t<tbody>\n\t\t<tr>\n\t\t\t<td><span style=\"font-size:14px;\"><strong>部件名称/ Component Name</strong></span></td>\n\t\t\t<td><span style=\"font-size:14px;\"><strong>部件功能描述/ Description of Component Functions </strong></span></td>\n\t\t\t<td><span style=\"font-size:14px;\"><strong>Component Role</strong></span></td>\n\t\t\t<td><strong>Base</strong></td>\n\t\t</tr>\n\t\t<tr>\n\t\t\t<td>\n\t\t\t<div><a class=\"uid with-tooltip\" tabindex=\"-1\" data-placement=\"right\" data-original-title=\"\" info=\"/pm/VEHICLE/tooltip/Requirement/29634\" href=\"https://devprom.e-kama.com/pm/VEHICLE/R-29634\">[VEHICLE:R-29634]</a> DCM_RR</div>\n\t\t\t</td>\n\t\t\t<td>\n\t\t\t<div>1.\t发送右后门状态<br />\nSend Right rear door status</div>\n\t\t\t</td>\n\t\t\t<td>\n\t\t\t<div>Related</div>\n\n\t\t\t<p> </p></td>\n\t\t\t<td>\n\t\t\t<div>{ComponentNameBackward.UCFl2CompBackward.FuncScope}</div>\n\n\t\t\t<p> </p></td>\n\t\t</tr>\n\t</tbody>\n</table><p> </p>\n
"""


def convert_to_markdown(html):
    options = {
        "heading_style": "ATX",
        "bullets": "-",
        "strip": ["style", "paraeid", "paraid", "align", "img"],
        "wrap": 0,
    }

    soup = BeautifulSoup(html, "html.parser")
    for br in soup.find_all("br"):
        br.decompose()

    markdown = md(str(soup), **options)

    lines = markdown.split("\n")
    cleaned_lines = []
    prev_empty = False

    for line in lines:
        line = line.strip()
        if line or not prev_empty:
            cleaned_lines.append(line)
        prev_empty = not line

    return "\n".join(cleaned_lines)


print(convert_to_markdown(html))
