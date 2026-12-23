---
title: Một con số cần một đơn vị
source: content/F1-biology-by-the-numbers/02-honest-digits/02-a-number-needs-a-unit.md
source_hash: efb282b6
translator: agent:f1-ch02
reviewed_by: ""
---

Trước khi đếm chữ số, ta phải chắc rằng một con số có nghĩa gì đó đã. Một con số trơ trọi trong sinh học gần như không bao giờ có nghĩa. "Tế bào là 10" không nói gì: mười cái gì? Mười micrômét ngang, mười picôgam khối lượng, mười phút tuổi, mười nghìn trong một giọt? Một đại lượng đo được luôn là hai thứ gắn lại: một con số thuần và một đơn vị nói một của cái thứ ấy là gì. Viết đại lượng ra thì bạn phải viết cả hai.

$$ \text{đại lượng} = \text{con số} \times \text{đơn vị}. $$

Một độ dài \qty{1.7}{m} là con số 1,7 nhân đơn vị mét: nó nói độ dài là 1,7 mét chuẩn đặt nối đuôi nhau. Đổi đơn vị thì con số đổi theo, dù bản thân độ dài không đổi: cùng chiều cao ấy là \qty{1.7}{m}, hay \qty{170}{cm}, hay \qty{1700}{mm}. Ba cách nói cùng một điều. Đây là vì sao một con số không có đơn vị không thể đúng hay sai: nó chưa phải một phát biểu về thế giới.

Khoa học cố định các đơn vị sao cho một phép đo làm ở phòng thí nghiệm này mang cùng một nghĩa ở phòng khác. Bộ thống nhất là Hệ Đơn vị Quốc tế, SI [@bipm2019]. Nó dựng trên vài đơn vị cơ bản, và sinh học tựa vào những đơn vị này:

| Đại lượng | Đơn vị | Kí hiệu |
| --- | --- | --- |
| chiều dài | mét | m |
| khối lượng | kilôgam | kg |
| thời gian | giây | s |
| lượng chất | mol | mol |
| nhiệt độ | kelvin | K |

Từ những đơn vị này sinh ra đơn vị cho mọi thứ khác, bằng cách nhân và chia. Một thể tích là một độ dài lập phương, nên đơn vị của nó là mét khối, $\mathrm{m^3}$; trong phòng thí nghiệm lít, $\mathrm{L}$, một phần nghìn mét khối, thì tiện tay hơn. Một nồng độ là một lượng chất trong một thể tích, với đơn vị $\mathrm{mol/L}$. Một tốc độ là một độ dài trong một thời gian, $\mathrm{m/s}$. Bạn không phải học một đơn vị mới cho mỗi đại lượng mới; bạn dựng nó từ các đơn vị cơ bản, và cách bạn dựng nó thường cho bạn biết đại lượng là gì.

Các đơn vị cũng canh giữ phép tính của bạn. Đơn vị nhân và triệt tiêu như các con số, và một kết quả có đơn vị ra sai là một kết quả có một lỗi trong đó. Nếu bạn chia một khối lượng tính bằng kilôgam cho một thể tích tính bằng mét khối, đáp số tính bằng $\mathrm{kg/m^3}$, một mật độ, và nếu bạn đang cố tìm một mật độ thì đó là một dấu hiệu tốt. Nếu thay vào đó đơn vị ra thành $\mathrm{kg \cdot m^3}$, thì bạn đã nhân nơi lẽ ra phải chia. Mang các đơn vị suốt một phép tính là phép kiểm rẻ nhất có được, và bạn không bao giờ nên bỏ chúng.

::: example ex:f1-02-density-of-a-cell (Các đơn vị dẫn đường)
Một tế bào có khối lượng khoảng \qty{1}{ng} và một thể tích khoảng \qty{1000}{\micro m^3}. Mật độ của nó là khối lượng trên thể tích. Giữ các đơn vị:
$$ \frac{\qty{1e-12}{kg}}{\qty{1e-15}{m^3}} = \qty{1e3}{kg/m^3}. $$
Đáp số ra tính bằng $\mathrm{kg/m^3}$, đơn vị của một mật độ, nên hình dạng của phép tính là đúng. Con số, $10^{3}$, là mật độ của nước, đúng như một tế bào phải thế: một tế bào chủ yếu là nước, và nó không nổi cao cũng không chìm nhanh trong nước.
:::

Có đơn vị rồi, một con số là một phát biểu thật, và ta có thể hỏi câu hỏi kế tiếp: nó lớn chừng nào, và ta tin bao nhiêu chữ số của nó? Độ lớn đến trước, trong @sec:the-powers-of-ten, rồi tới các chữ số, trong @sec:how-many-digits-are-real.

::: check chk:f1-02-bare-number
Một bạn cùng lớp viết trong một báo cáo: "đường kính là 8". Hãy cho hai đại lượng khác nhau về một tế bào mà "8" có thể đại diện, mỗi đại lượng với một đơn vị hợp lí, và nói vì sao báo cáo không thể kiểm được như nó đang là.
:::

::: check chk:f1-02-unit-check
Bạn chia một quãng đường tính bằng mét cho một tốc độ tính bằng mét trên giây. Hãy tính ra đơn vị của đáp số, và nói đó là loại đại lượng gì.
:::
