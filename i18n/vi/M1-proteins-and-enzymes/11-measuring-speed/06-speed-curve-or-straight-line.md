---
title: Đường cong hay đường thẳng?
source: content/M1-proteins-and-enzymes/11-measuring-speed/06-speed-curve-or-straight-line.md
source_hash: "743c3aab"
translator: agent:m1-ch11
reviewed_by: ""
---

Bạn có bảng số năm 1913, một cây bút chì và một cái thước. Bạn muốn có $V_\mathrm{max}$ và $K_\mathrm{M}$. Nhìn qua đường cong thì không thấy được số nào: các điểm leo tới một cái trần mà chúng không bao giờ chạm, và thước kẻ không đi theo đường cong.

Năm 1934 Hans Lineweaver và Dean Burk chỉ ra một cách để dùng thước [@lineweaver1934]. Lấy định luật và lật ngược cả hai vế:

$$ \frac{1}{v} = \frac{1}{V_\mathrm{max}} + \frac{K_\mathrm{M}}{V_\mathrm{max}}\cdot\frac{1}{[\text{S}]}. $$ {#eq:m1-11-reciprocal}

Vẽ $1/v$ theo $1/[\text{S}]$, và định luật trở thành một đường thẳng. Nó gặp trục đứng ở $1/V_\mathrm{max}$, và độ dốc của nó là $K_\mathrm{M}/V_\mathrm{max}$. Suốt nhiều thập kỉ đây là cách quen dùng. Phép đại số thì đúng. Rắc rối đến cùng với sai số của phép đo.

## Nghịch đảo làm gì với một sai số

::: example ex:m1-11-stretched-error (Cùng một sai số, hai lần)
Giả sử mỗi tốc độ của thí nghiệm thứ hai có thể sai 0,002 độ mỗi phút, lên hoặc xuống.

*Một bình nhanh.* Tốc độ là 0,0750. Nghịch đảo của nó là 13,3. Với sai số, nó nằm giữa $1/0.077 = 13.0$ và $1/0.073 = 13.7$. Điểm có thể xê dịch 0,7.

*Bình chậm nhất.* Tốc độ là 0,0267. Nghịch đảo của nó là 37,5. Với sai số, nó nằm giữa $1/0.0287 = 34.8$ và $1/0.0247 = 40.5$. Điểm có thể xê dịch 5,7.

Sai số vốn như nhau. Trong đồ thị mới, với bình chậm nó lớn gấp $5.7/0.7 = 8$ lần.
:::

Và trong đồ thị mới, các bình chậm nằm xa bên phải, còn các bình nhanh chen chúc gần trục (@fig:m1-11-straight-lines). Vậy điểm có sai số lớn nhất lại kéo đường thẳng mạnh nhất.

::: figure fig:m1-11-straight-lines {fig=m1-11-straight-lines width=1 alt="Hai đồ thị của cùng bảy tốc độ. Trái, tốc độ theo sucrose: bảy điểm có thanh sai số dài bằng nhau, trải dọc một đường cong đi ngang dần. Phải, một chia cho tốc độ theo một chia cho sucrose: cũng các điểm ấy trên một đường thẳng. Bốn điểm chen chúc bên trái với những thanh tí hon, còn điểm cuối, xa bên phải, có một thanh dài."}
Cùng bảy bình, vẽ hai lần. Mỗi thanh cho thấy một sai số 0,002 độ mỗi phút. Trong đồ thị của các tốc độ (trái), các thanh dài bằng nhau. Trong đồ thị của các nghịch đảo (phải), thanh của bình chậm nhất dài gấp khoảng tám lần thanh của bình nhanh nhất. Dữ liệu của Michaelis và Menten [@michaelis1913].
:::

Máy tính không cần thước. Nó có thể thử các cặp $V_\mathrm{max}$ và $K_\mathrm{M}$ trên *các tốc độ đúng như đã đo*, rồi lấy cặp có tổng bình phương khoảng cách giữa các điểm và đường cong nhỏ nhất. Đó là phương pháp [[least-squares>|bình phương tối thiểu]], ở đây dùng cho một đường cong.

## Hãy tự làm

::: lab lab:m1-11-table-of-1913 (Khớp bảng số năm 1913) {kind=data data=michaelis-menten-1913 hazard=0 minutes=60 people=none}
*Câu hỏi.* $V_\mathrm{max}$ và $K_\mathrm{M}$ nào mô tả thí nghiệm thứ hai của Michaelis và Menten? Chúng thay đổi bao nhiêu theo phương pháp?

*Dự đoán của bạn.* Hãy đọc điểm nửa từ bảng ở đầu @sec:speed-levels-off, bằng mắt. Viết nó ra.

*Trước hết, một quyết định.* Bình có \qty{770}{mmol/L} chạy chậm hơn bình có 385. Định luật không thể làm thế, dù các hằng số của nó là bao nhiêu. Các tác giả cho là do dung dịch, vì mỗi lít chứa 264 gam đường. Vậy hãy quyết định *trước khi khớp* xem định luật có dành cho bình này không, và viết ra lí do. Nếu quyết định sau khi khớp, bạn sẽ bị cám dỗ chọn câu trả lời mà bạn thích.

*Cách làm.*

1. Mở `extract/rates.csv` trong thư mục dữ liệu. Lấy các hàng của thí nghiệm 2. Tạm bỏ hàng có \qty{0.77}{mol/L} ra.
2. Trong một bảng tính, dành hai ô cho $V_\mathrm{max}$ và $K_\mathrm{M}$, và bắt đầu với 0,08 và 15.
3. Thêm một cột cho tốc độ mà định luật cho, và một cột cho bình phương hiệu số với tốc độ đo được. Cộng cột ấy lại.
4. Thay đổi hai ô cho tới khi tổng nhỏ hết mức bạn làm được, bằng tay hoặc bằng công cụ giải của chương trình. Đó là phép khớp trực tiếp.
5. Bây giờ thêm các cột cho $1/[\text{S}]$ và $1/v$, và để chương trình vẽ đường thẳng. Tính $V_\mathrm{max}$ và $K_\mathrm{M}$ từ độ cao của nó tại số không và từ độ dốc.
6. Đưa hàng có \qty{0.77}{mol/L} trở lại, và làm lại cả hai cách.

*Điều gì có thể sai.* Các tốc độ ban đầu được kẻ bằng mắt. Mỗi bình chỉ chạy một lần, nên bảng không cho biết một lần lặp lại sẽ khác bao nhiêu.

*Tiếp theo.* Làm như thế với thí nghiệm 1, vốn có một nửa enzyme.
:::

Hãy làm trước khi đọc tiếp.

## Chúng tôi tìm thấy gì

Bảy bình, khớp trực tiếp: $V_\mathrm{max}$ = 0,0801 ± 0,0015 độ mỗi phút và $K_\mathrm{M}$ = 17,8 ± \qty{1.3}{mmol/L}. Các số đứng sau dấu ấy là [[standard-error>|sai số chuẩn]]. Đường cong lệch khỏi các điểm chừng 0,002, không theo quy luật nào. Michaelis và Menten có 16,7 từ một hình vẽ trên giấy với thang logarit.

Từ cùng bảy bình ấy, đường thẳng qua các nghịch đảo cho 0,0762 và 15,0. $K_\mathrm{M}$ của nó cách phép khớp trực tiếp hơn hai lần sai số chuẩn. Bình chậm nhất nhanh hơn đường cong một chút, và nó kéo đường thẳng xuống.

Với bình thứ tám, phép khớp trực tiếp cho 0,0745 và 14,4. Khi đó đường cong chạy quá thấp qua những điểm tốt từ 96 đến 385 và quá cao ở 770. Một phép khớp lúc nào cũng cho bạn hai con số. Chúng có nghĩa gì hay không, bạn chỉ thấy khi nhìn các điểm bên cạnh đường cong.

## Phương pháp nào gần sự thật hơn?

Một bảng không trả lời được, vì không ai biết $K_\mathrm{M}$ thật của cái bình ấy. Vậy hãy xoay ngược câu hỏi. Lấy một đường cong thật có $K_\mathrm{M}$ = 16,7 và $V_\mathrm{max}$ = 0,078, thêm những sai số ngẫu nhiên nhỏ vào bảy bình, rồi khớp. Làm thế 4 000 lần. Chúng tôi đã làm trên máy tính, với sai số 0,003 độ mỗi phút. Chín phần mười ở giữa của các câu trả lời nằm ở đây:

| Phương pháp | $K_\mathrm{M}$, mmol/L |
| --- | --- |
| khớp trực tiếp đường cong | 13,5 đến 20,5 |
| đường thẳng, $1/v$ theo $1/[\text{S}]$ | 11,8 đến 25,0 |

Tính trung bình thì đường thẳng không sai. Nhưng nó bất định gần gấp đôi, từ cùng một công việc trên bàn thí nghiệm. Hai kiểu đồ thị đường thẳng khác kéo giãn sai số ít hơn. Sencer Buzrul thử cả ba kiểu trên mười hai bảng đã công bố, bên cạnh phép khớp trực tiếp. Phép khớp trực tiếp làm tốt nhất, còn đường nghịch đảo không gần nó nhất ở bảng nào [@buzrul2026].

Vậy cứ vẽ đường thẳng nếu bạn thích. Đó là một cách tốt để *trình bày* dữ liệu, và Chương 14, Chặn một enzyme, dùng nó cho việc ấy. Còn các con số, hãy lấy từ đường cong.

::: check chk:m1-11-read-line
Một đường thẳng qua các nghịch đảo gặp trục đứng ở 0,02 và có độ dốc 0,06. Đơn vị là phút trên độ, và cơ chất tính bằng mmol/L. Tìm $V_\mathrm{max}$ và $K_\mathrm{M}$.
:::

::: check chk:m1-11-crowded-points
Bạn đo được năm bình. Một người bạn đề nghị 100, 200, 300, 400 và 500 mmol/L sucrose cho một enzyme có $K_\mathrm{M}$ gần 18. Kế hoạch ấy sai ở đâu, và bạn đề nghị gì?
:::
