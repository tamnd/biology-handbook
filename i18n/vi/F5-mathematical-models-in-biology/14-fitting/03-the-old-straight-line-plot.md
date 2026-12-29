---
title: Đồ thị đường thẳng ngày xưa
source: content/F5-mathematical-models-in-biology/14-fitting/03-the-old-straight-line-plot.md
source_hash: "b9b488fd"
translator: agent:f5-ch14
reviewed_by: ""
---

Một cây thước, một cây bút chì và giấy kẻ ô nhỏ: đó là dụng cụ tính toán của một phòng thí nghiệm năm 1934. Thước không vẽ được một đường cong đi ngang dần, và chẳng ai muốn thử chín điểm nửa bằng tay. Vì thế Hans Lineweaver và Dean Burk lật ngược quy luật lại, và nó thành một đường thẳng [@lineweaver1934].

## Lật quy luật lại

Hãy lấy một chia cho cả hai vế của @eq:f5-14-rate, rồi tách phân số ra:

$$ \frac{1}{v} = \frac{K_\mathrm{M} + s}{V_\mathrm{max}\,s} = \frac{1}{V_\mathrm{max}} + \frac{K_\mathrm{M}}{V_\mathrm{max}}\cdot\frac{1}{s}. $$ {#eq:f5-14-upside-down}

Hãy vẽ $1/v$ theo $1/s$. Quy luật nói rằng các điểm nằm trên một đường thẳng. Nó gặp trục đứng ở $1/V_\mathrm{max}$, và độ dốc của nó là $K_\mathrm{M}/V_\mathrm{max}$. Đặt thước, đọc hai con số, thế là xong.

Với dữ liệu hoàn hảo, đường thẳng và đường cong cho cùng hai con số. Nhưng dữ liệu có sai số, và sai số không còn nguyên vẹn sau khi lật.

::: example ex:f5-14-stretched-error (Cùng một sai số, sau khi lật)
Giả sử mỗi tốc độ có thể sai 0,67 miliđộ mỗi phút, bằng phần dư thường gặp của @ex:f5-14-average-gap.

*Ống nhanh nhất.* Tốc độ là 36,36, và $1/36.36 = 0.0275$. Nếu nó bị đọc thấp đi 0,67, ta được $1/35.69 = 0.0280$. Điểm ấy dời đi 0,0005.

*Ống chậm nhất.* Tốc độ là 8,66, và $1/8.66 = 0.1155$. Nếu nó bị đọc thấp đi 0,67, ta được $1/7.99 = 0.1252$. Điểm ấy dời đi 0,0097.

Cùng một sai số ở bàn thí nghiệm làm điểm chậm nhất dời xa gấp khoảng 19 lần điểm nhanh nhất.
:::

Một bước nhỏ cỡ $e$ của $v$ làm $1/v$ dời đi khoảng $e/v^2$, vì đạo hàm của $1/v$ là $-1/v^2$. Ống chậm nhất chậm hơn 4,2 lần, và $4.2^2 = 18$. Điều này khớp với ví dụ.

Mà điểm lung lay ấy đứng ở đâu? Nó có ít đường nhất, nên nó có $1/s$ lớn nhất. Nó nằm tít bên phải, cách xa mọi điểm khác, đúng chỗ mà một điểm kéo đường thẳng mạnh nhất. Đồ thị này trao tiếng nói to nhất cho nhân chứng kém nhất.

## Nó làm gì với các con số

Với bảy ống nguyên như thế, đường thẳng cho $V_\mathrm{max} = 39.5$ và $K_\mathrm{M} = 18.4$. Đường cong đã cho 39,1 và 17,9. Hai kết quả gần nhau, nhưng đó là may. Hãy đổi tốc độ chậm nhất đi một phần dư thường gặp, 0,67, xuống hoặc lên. Đường cong dời điểm nửa tới 18,3 hoặc 17,5. Đường thẳng dời tới 21,2 hoặc 16,1. Phần (a) của @fig:f5-14-straight-line cho thấy một điểm làm cả đường thẳng đu đưa ra sao.

Giờ hãy để máy tính làm lại thí nghiệm 10 000 lần. Trong mỗi thí nghiệm tự tạo, hai con số thật là 39,1 và 17,9, và mỗi tốc độ nhận một sai số ngẫu nhiên với [[standard-deviation>|độ lệch chuẩn]] 0,67. Rồi cả hai cách phải tìm lại điểm nửa.

| Cách làm | 95 phần trăm ở giữa của 10 000 điểm nửa |
| --- | --- |
| bình phương tối thiểu trên đường cong | 16,0 đến 19,9 |
| đường thẳng qua các điểm đã lật | 14,0 đến 24,0 |

::: figure fig:f5-14-straight-line {fig=f5-14-straight-line width=1 alt="Phần a: một chia cho tốc độ theo một chia cho lượng đường. Sáu chấm nằm trên một đường thẳng và chen nhau bên trái; chấm cuối đứng tít bên phải, với một vòng tròn rỗng ở trên và một ở dưới. Hai đường đứt nét dẫn tới hai vòng tròn rỗng và tách khỏi đường liền. Phần b: hai cái gò của các điểm nửa từ 10 000 thí nghiệm tự tạo. Gò của đường cong cao và hẹp, từ 16 tới 20. Gò của đường thẳng thấp và rộng, từ 14 tới 24."}
(a) Bảy ống sau khi lật. Vòng tròn rỗng: tốc độ chậm nhất, sai đi một phần dư thường gặp xuống hoặc lên. Nét đứt: những đường thẳng theo sau. (b) Điểm nửa từ 10 000 thí nghiệm tự tạo với giá trị thật 17,9, đánh dấu dưới trục. Dữ liệu từ [@michaelis1913], thí nghiệm từ chương trình của chúng tôi.
:::

Giữa của cả hai đống đều nằm gần 17,9, nên không cách nào lệch hẳn về một phía. Nhưng đường thẳng thì kém chắc chắn gấp hai lần rưỡi, từ cùng một công sức ở bàn thí nghiệm.

Lỗi không phải ở chỗ nó thẳng. Bình phương tối thiểu coi mọi phần dư nghiêm trọng như nhau. Với các tốc độ thì như vậy là công bằng, còn sau khi lật thì không còn công bằng nữa. Bạn có thể sửa: cho mỗi điểm đã lật trọng số $v^4$, và đường thẳng quay về gần đường cong. Nhưng khi ấy bạn cần máy tính, mà có máy tính thì bạn khớp thẳng đường cong được rồi.

*Hãy khớp những con số mà bạn đã đo, với những sai số mà chúng có.* Nếu bạn lật ngược, bình phương hay lấy logarit dữ liệu, bạn cũng làm thay đổi sai số. Đôi khi việc này có ích: những sai số tỉ lệ với độ lớn của số đếm trở nên bằng nhau trong logarit của nó.

## Hai cách khớp

::: lab lab:f5-14-fit-1913 (Hai phép khớp cho các ống của năm 1913) {kind=data data=michaelis-menten-1913 hazard=0 minutes=60 people=none}
*Câu hỏi.* Bài báo còn một loạt khác, thí nghiệm 4, với lượng enzyme gần bằng bảy ống của ta. Hai cách khớp có tìm ra cùng một enzyme trong đó không?

*Dự đoán của bạn.* Điểm nửa phải như nhau. Hãy viết ra cách nào sẽ tới gần 17,9 hơn, và bạn nghĩ cách kia sẽ lệch bao xa.

*An toàn.* Bạn làm việc với những con số trên giấy. Một máy tính bỏ túi là đủ, và một bảng tính thì nhanh hơn.

*Dữ liệu của bạn.* Đây là các dòng của thí nghiệm 4 trong `extract/rates.csv`, ở thư mục dữ liệu [@michaelis1913]:

| Đường, mmol/L | 24 | 48 | 96 | 193 | 385 | 770 |
| --- | --- | --- | --- | --- | --- | --- |
| Tốc độ, miliđộ mỗi phút | 20,7 | 28,4 | 34,5 | 37,4 | 36,5 | 29,7 |

*Trước hết, một quyết định.* Ống đặc nhất chậm hơn hai ống trước nó, mà quy luật thì không bao giờ đi xuống được. Vậy ống này cho thấy một điều mà quy luật bỏ qua. Hãy quyết định có dùng nó hay không *trước khi* bạn khớp, và viết ra vì sao.

*Các bước.*

1. *Đường cong.* Lấy $K_\mathrm{M} = 10$. Tính $h$ cho mỗi ống, rồi tính tốc độ cao nhất tốt nhất bằng @eq:f5-14-best-top, rồi tính độ lệch.
2. Làm lại với 15, 20, 25 và 30. Vẽ độ lệch theo $K_\mathrm{M}$ rồi đọc điểm thấp nhất.
3. *Đường thẳng.* Tính $1/s$ và $1/v$ cho mỗi ống. Vẽ các điểm rồi đặt một đường thẳng qua chúng, bằng thước hoặc bằng công thức của Tập F4.
4. Đọc $V_\mathrm{max}$ và $K_\mathrm{M}$ từ độ cao tại không và từ độ dốc.
5. Làm lại cả hai một lần nữa, với quyết định ngược lại về ống đặc nhất.

*Điều gì có thể sai.* Mỗi ống chỉ chạy một lần, nên bảng không cho thấy một lần làm lại sẽ khác bao nhiêu. Các tốc độ là những độ dốc được kẻ bằng tay.

*Sau bài thực hành.* Hãy giữ tờ giấy: bạn cần các độ lệch trong @sec:how-sure-of-a-fitted-number.
:::

Hãy làm trước khi đọc tiếp.

::: remark rem:f5-14-three-series (Chúng tôi tìm được gì)
Chúng tôi bỏ ống đặc nhất của thí nghiệm 2 và thí nghiệm 4. Mọi con số đều từ chương trình của chúng tôi.

| Thí nghiệm | Đường cong: $V_\mathrm{max}$ | Đường cong: $K_\mathrm{M}$ | Đường thẳng: $V_\mathrm{max}$ | Đường thẳng: $K_\mathrm{M}$ |
| --- | --- | --- | --- | --- |
| 1, bảy ống | 39,1 | 17,9 | 39,5 | 18,4 |
| 2, bảy ống, enzyme gấp đôi | 80,1 | 17,8 | 76,2 | 15,0 |
| 4, năm ống | 40,3 | 20,6 | 41,3 | 23,2 |

Enzyme gấp đôi cho tốc độ cao nhất gấp đôi, còn điểm nửa giữ nguyên. Đường cong tìm được các điểm nửa từ 17,8 đến 20,6. Đường thẳng tìm được chúng từ 15,0 đến 23,2, cho cùng một enzyme.

Khi có ống đặc nhất của thí nghiệm 4 trong bảng, đường cong rơi xuống $K_\mathrm{M} = 14.0$, và độ lệch nhảy từ 6,8 lên 63. Cú nhảy ấy là lời cảnh báo.
:::

::: check chk:f5-14-which-tube-shouts
Bạn vẽ $1/v$ theo $1/s$, và một điểm nằm xa đường thẳng, ở tít bên phải. Hãy đưa ra hai cách giải thích, và nói bạn làm sao để biết cách nào đúng.
:::
