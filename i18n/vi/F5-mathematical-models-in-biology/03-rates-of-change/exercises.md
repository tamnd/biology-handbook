---
title: Bài tập
source: content/F5-mathematical-models-in-biology/03-rates-of-change/exercises.md
source_hash: "686e156e"
translator: agent:f5-ch03
reviewed_by: ""
---

Một sao là một bài ngắn, ba sao là một dự án nhỏ. Hãy nói mỗi phương trình bằng lời trước khi tính với nó. Những con số không ghi nguồn là bịa ra cho bài tập.

::: exercise exr:f5-03-words-to-terms {level=1 kind=context}
Hãy viết phương trình tốc độ cho mỗi câu chuyện, và nói mỗi chữ thay cho cái gì.

1. Mỗi giờ một tiệm bánh đặt 40 ổ bánh mì lên kệ, và bánh trên kệ được bán với tốc độ một phần ba mỗi giờ.
2. Vi khuẩn trong nước dùng mới thì phân chia, và mỗi con cũng có một khả năng nhỏ, không đổi, là chết đi.
3. Mỗi ngày kho của một bệnh viện phát ra 25 hộp găng tay. Không có gì nhập vào.
:::

::: exercise exr:f5-03-read-half-life {level=1 kind=data}
Một chất trong máu của một người được đo cứ hai giờ một lần. Những mẫu đầu bị thiếu.

| Giờ | 4 | 6 | 8 | 10 | 12 |
|---|---|---|---|---|---|
| Nồng độ, mg/L | 6,0 | 4,8 | 3,8 | 3,1 | 2,4 |

Đây có phải là sự giảm theo phần bằng nhau không? Tìm thời gian bán huỷ. Định luật cho giá trị bao nhiêu ở giờ 0, và vì sao bạn không nên tin giá trị ấy?
:::

::: exercise exr:f5-03-spot-the-unit {level=1 kind=context}
Trong phương trình $dN/dt = r\,N - m$, chữ $N$ đếm số cá trong ao và $t$ tính bằng tuần. $r$ và $m$ có đơn vị gì? Một người bạn đo được $r = 0.02$ mỗi ngày và đưa nguyên con số này vào phương trình. Giá trị đúng là bao nhiêu?
:::

::: exercise exr:f5-03-reading-room {level=1 kind=estimation}
Bạn đếm được 90 người đọc trong một thư viện. Ở cửa, trong một giờ có 30 người vào, và khoảng chừng ấy người ra. Trung bình một người đọc ở lại bao lâu? Câu trả lời của bạn dựa trên giả định nào?
:::

::: exercise exr:f5-03-shrinking-steps {level=2 kind=computation}
Một lượng 100 đơn vị suy giảm với $g = 0.2$ mỗi giờ.

1. Tính lượng còn lại sau năm giờ bằng một bước 5 giờ, bằng hai bước 2,5 giờ và bằng năm bước một giờ. So với nghiệm của phương trình.
2. Một bước mười giờ cho lượng còn lại sau mười giờ là bao nhiêu? Điều này nói gì về các bước?
:::

::: exercise exr:f5-03-two-people {level=2 kind=estimation}
Lúc trưa, hai người có cùng nồng độ caffeine. Thời gian bán huỷ của họ là 3,5 giờ và 6,0 giờ.

1. Lúc nửa đêm, mỗi người còn lại bao nhiêu phần của lượng ban đầu, và hai người khác nhau bao nhiêu lần?
2. Hai thời gian bán huỷ khác nhau 1,7 lần. Vì sao số lần kia lại lớn hơn, và sau 24 giờ nó là bao nhiêu?
:::

::: exercise exr:f5-03-outer-eggs {level=2 kind=data}
Trong một cách xếp khác của nhóm tám quả trứng cút, phần ngoài có các nhiệt độ vỏ trung bình sau đây trong không khí 12 °C [@salek2015]:

| Phút | 0 | 7,8 | 16,3 | 23,4 | 32,9 |
|---|---|---|---|---|---|
| Vỏ, °C | 33,39 | 28,30 | 22,69 | 19,76 | 17,55 |

1. Tìm tốc độ $g$ từ điểm đầu và điểm cuối, và thời gian để độ lệch giảm một nửa.
2. Tìm $g$ cho từng khoảng trong bốn khoảng. Nó giảm đều, như ở trứng đơn lẻ, hay nhảy lên nhảy xuống?
:::

::: exercise exr:f5-03-design-milk {level=2 kind=context}
Một người bạn nói rằng trà có sữa giữ ấm lâu hơn trà không sữa. Hãy lên kế hoạch một phép thử với hai cái ly và một nhiệt kế nhà bếp. Nêu điều duy nhất mà bạn thay đổi, những gì bạn giữ như nhau, con số mà bạn so sánh, bạn lặp lại bao nhiêu lần, và một kết quả cho thấy bạn mình sai.
:::

::: exercise exr:f5-03-judge-page {level=2 kind=context}
Một trang web viết: "Caffeine có thời gian bán huỷ 5,7 giờ, nên sau 11,4 giờ nó đã ra khỏi cơ thể bạn. Nếu nó ở lại lâu hơn, gan của bạn bị bệnh." Hãy đánh giá cả hai câu.
:::

::: exercise exr:f5-03-lake {level=2 kind=estimation}
Một cái hồ nhỏ chứa 2 000 000 mét khối nước. Mỗi ngày một con sông đem vào 50 000 mét khối, và cũng chừng ấy chảy ra. Có một lần muối lọt vào hồ và đã hoà đều.

1. Viết phương trình tốc độ cho lượng muối và tìm $g$.
2. Bao lâu thì một nửa số muối mất đi, và bao lâu thì còn 5 phần trăm?
3. Nêu một điều ở hồ thật làm thời gian ấy dài hơn.
:::

::: exercise exr:f5-03-straight-fall {level=2 kind=data}
Rượu trong máu của một người lớn được đo mỗi giờ, tính bằng miligam trong 100 mililít: 80, 66, 52, 38, 24.

1. Các số này theo định luật nào?
2. Có người chỉ dùng hai giá trị đầu, giả định phần bằng nhau và dự đoán giá trị sau bốn giờ. Họ được bao nhiêu?
3. Giá trị kế tiếp đo được là 12 chứ không phải 10. Hãy nêu một lí do lấy từ chương này.
:::

::: exercise exr:f5-03-two-ways-out {level=2 kind=derivation}
Một chất rời khỏi máu cùng lúc theo hai đường: mỗi phân tử ra qua gan với tốc độ $g_1$ và qua thận với tốc độ $g_2$.

1. Chỉ ra rằng chất ấy suy giảm theo những phần bằng nhau.
2. Nếu gan là lối ra duy nhất, thời gian bán huỷ sẽ là 6 giờ. Nếu thận là lối ra duy nhất, nó sẽ là 3 giờ. Tìm thời gian bán huỷ khi có cả hai, và nói vì sao nó không phải là trung bình của hai số.
:::

::: exercise exr:f5-03-mean-stay-proof {level=3 kind=derivation}
Chỉ ra rằng khi suy giảm theo những phần bằng nhau, thời gian lưu trung bình của một phân tử là $1/g$. Dùng điều sau: giữa $t$ và $t + dt$, có một phần $g\,e^{-g t}\,dt$ của mọi phân tử ra đi, sau khi đã ở lại một thời gian $t$. Sau đó giải thích bằng lời vì sao thời gian lưu trung bình dài hơn thời gian bán huỷ.
:::

::: exercise exr:f5-03-below-zero {level=3 kind=derivation}
Hãy đổi mô hình của lũ cò. Cò vẫn bay tới với tốc độ không đổi $k$. Bây giờ mỗi giờ một người trông ruộng bắt một số không đổi $m$ con và đưa đi nơi khác, và không con nào tự bay đi.

1. Viết phương trình và giải nó.
2. Với những giá trị nào của $k$, $m$ và $x_0$ thì con số mãi mãi lớn hơn hoặc bằng không?
3. Ở đây điều kiện nào của @prop:f5-03-never-negative bị vi phạm? Hãy sửa phương trình bằng lời, để lời hứa lại đúng.
:::

::: exercise exr:f5-03-gut-then-blood {level=3 kind=derivation}
Caffeine bắt đầu ở ruột, với lượng $a_0$. Mỗi phân tử trong ruột đi vào máu với tốc độ $h$, và mỗi phân tử trong máu mất đi với tốc độ $g$. Gọi $a$ là lượng trong ruột và $b$ là lượng trong máu.

1. Vẽ hai ô và viết hai phương trình tốc độ.
2. Giải phương trình thứ nhất. Sau đó lấy đạo hàm để chỉ ra rằng $b = \dfrac{a_0 h}{h - g}\left(e^{-g t} - e^{-h t}\right)$ là nghiệm của phương trình thứ hai, với $h \ne g$.
3. Lấy $h = 2$ mỗi giờ và $g = 0.12$ mỗi giờ. Khi nào lượng trong máu lớn nhất, và khi ấy nó bằng bao nhiêu phần của $a_0$?
4. Sau vài giờ, bạn thấy hàm mũ nào trong hai hàm mũ trên giấy logarit?
:::
