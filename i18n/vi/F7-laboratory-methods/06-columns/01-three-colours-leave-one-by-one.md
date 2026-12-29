---
title: Ba màu rời đi lần lượt
source: content/F7-laboratory-methods/06-columns/01-three-colours-leave-one-by-one.md
source_hash: "58ac5bef"
translator: agent:f7-ch06
reviewed_by: ""
---

Hai người bạn đi trên cùng một con phố với cùng tốc độ. Một người ghé nhìn mỗi hai cửa hàng một lần, người kia mỗi mười cửa hàng một lần. Sau một giờ họ cách nhau rất xa, mà chẳng ai bước nhanh hơn ai.

Đó là toàn bộ ý tưởng của một cái cột. Bạn đã gặp nó ở Tập F3 với tên [[chromatography|sắc ký]]: một chất lỏng mang hỗn hợp đi qua một thứ đứng yên. Nhà thực vật học Mikhail Tsvet, còn viết là Tswett, đặt tên cho phương pháp năm 1906, khi tách các màu của lá cây [@tsvet1906]. Ở đó còn hai câu hỏi để ngỏ. Vì sao một dải rộng ra? Và bao nhiêu chặng dừng thì đủ?

## Máy nhìn thấy gì

Phần lớn protein không có màu. Vì vậy ở cuối cột có một máy dò, một ô cửa nhỏ với ngọn đèn ở một phía. Nhiều protein lấy bớt một chút ánh sáng tử ngoại, nhờ các vòng trong một số mạch bên của chúng (Chương 8, Ánh sáng). Máy dò vẽ một đường: lượng ánh sáng bị thiếu, theo thể tích đã chảy ra.

Đường này là *sắc ký đồ*. Một protein đi ra tạo nên một quả đồi trên đường ấy, gọi là một *đỉnh*. Thể tích ứng với chóp của đỉnh là *thể tích rửa giải* của protein. "Rửa giải" nghĩa là rửa cho rời ra. Chất lỏng được gọi là dung dịch đệm, vì nó giữ cho pH ổn định.

Đường này cho thấy ánh sáng bị thiếu, và chỉ thế thôi. Nó không nói phân tử nào đã lấy ánh sáng, cũng không nói quả đồi do một hay năm loại phân tử tạo ra. Một cái tên đặt cạnh đỉnh là một khẳng định. Nó cần bằng chứng riêng, chẳng hạn một bản gel của các cốc nằm dưới đỉnh, hay một phép thử hoạt độ.

::: check chk:f7-06-what-a-peak-says
Một sắc ký đồ có một đỉnh cao, và các tác giả ghi "protein A" phía trên. Máy dò chưa cho bạn biết hai điều nào?
:::

## Cuộc đua có nhiều chặng dừng nhỏ

Bây giờ hãy dựng cuộc đua đơn giản nhất mà vẫn cư xử như một cái cột. Thời gian đi thành từng bước. Trong mỗi bước, một phân tử hoặc ở trong chất lỏng và được đưa lên một ô, hoặc đậu trên một hạt và nghỉ. Rồi sự may rủi lại quyết định, không nhớ gì về bước trước.

Cho phân tử A ở trong chất lỏng một nửa số bước, và phân tử B bốn bước trong mười. Mỗi phân tử đi theo lối riêng, tuỳ may rủi. Nhưng cả đám đông thì có quy luật, chính là quy luật của đồng xu mà bạn biết từ Tập F4.

Sau $n$ bước, một loại phân tử tiến lên với xác suất $p$ đã đi trung bình $np$ ô. Độ tản quanh điểm giữa ấy có [[standard-deviation|độ lệch chuẩn]] là $\sqrt{np(1-p)}$.

::: example ex:f7-06-small-stops (Hai đám đông sau 100 và sau 400 bước, với xác suất đặt ra)
*Sau 100 bước.* A đã đi trung bình $100 \times 0.5 = 50$ ô, và B $100 \times 0.4 = 40$. Khoảng cách là 10 ô. Các độ tản là $\sqrt{100 \times 0.5 \times 0.5} = 5$ và $\sqrt{100 \times 0.4 \times 0.6} = 4.9$ ô. Hai đám đông vẫn chồng lên nhau.

*Sau 400 bước.* Giờ A ở ô 200 và B ở ô 160. Khoảng cách là 40 ô, gấp bốn. Các độ tản là $\sqrt{400 \times 0.5 \times 0.5} = 10$ và $\sqrt{400 \times 0.4 \times 0.6} = 9.8$ ô. Chúng chỉ tăng gấp đôi.

*Điều cần nhớ.* Trong cuộc đua dài gấp bốn, khoảng cách tăng gấp bốn còn độ rộng tăng gấp hai. Vậy hai đám đông tách nhau ra, dù mỗi đám đều rộng thêm.
:::

@fig:f7-06-small-stops cho thấy hai đám đông. Ở hàng dưới cùng, mỗi loại trải trên nhiều ô, vậy mà hầu như không có A nào đứng giữa các B.

::: figure fig:f7-06-small-stops {fig=f7-06-small-stops width=1 alt="Ba hàng cho thấy hai loại phân tử đã đi được bao xa sau 25, 100 và 400 bước. Sau 25 bước, hai đống bi nằm chồng lên nhau. Sau 100 bước chúng chồng nhau một phần, với điểm giữa ở ô 50 và ô 40. Sau 400 bước, điểm giữa ở 200 và 160, và hai quả đồi hầu như không chạm nhau."}
Cuộc đua có nhiều chặng dừng nhỏ. Bi lam đặc tiến lên trong 5 trên 10 bước, bi nâu đỏ rỗng trong 4 trên 10 bước. Các đường cong là xác suất chính xác, vẽ với cùng một chiều cao. Mỗi loại có 40 viên bi được đặt bằng cách rút thăm, và chỉ vị trí theo chiều trái phải là có ý nghĩa.
:::

Vì thế một cái cột có hàng triệu hạt nhỏ. Một chặng dừng không quyết định điều gì: một phân tử A có thể nấn ná lâu hơn một phân tử B. Sau hàng trăm chặng dừng, những lúc may và lúc rủi bù cho nhau, và điều còn lại là khác biệt nhỏ giữa hai loại.

Vậy một dải rộng ra vì may rủi, và càng nhiều bước nó càng rộng. Các dải còn nở ra vì những lí do khác, chẳng hạn vì một số lối đi giữa các hạt ngắn hơn những lối khác.

## Hai người và một thứ bột ướt

Tháng 6 năm 1941, hai nhà hoá học của một phòng thí nghiệm về len ở Leeds trình bày tại một cuộc họp ở London. Archer Martin 31 tuổi và Richard Synge 26 tuổi. Các nhà sản xuất len trả tiền cho công việc này. Len chứa những amino acid nào, và mỗi loại bao nhiêu [@ettre2001]?

Một số amino acid giống nhau đến mức không phương pháp cũ nào tách chúng cho tốt. Nhưng trong hai chất như thế, một chất có thể tan trong nước tốt hơn trong chloroform một chút. Vì vậy hai người đã dựng một cỗ máy đẩy nước và chloroform đi ngược qua nhau trong nhiều ống. Nó cho 39 bước trao đổi. Họ canh máy ngày đêm, thay ca bốn giờ một lần, và hơi chloroform làm họ buồn ngủ. Về sau Martin gọi nó là một cỗ máy quái ác [@ettre2001].

Rồi đến ý nghĩ thay thế cỗ máy. Hai chất lỏng không cần cùng chuyển động. Hãy giữ yên một chất, và cho chất kia chảy qua nó. Họ lấy silica gel, thứ bột hút ẩm trong hộp cân, và cho nó ngậm nước. Họ nhồi bột vào một ống thuỷ tinh và cho chloroform chảy qua. Một chất màu trong nước chuyển sang đỏ ở nơi có acid, và nhờ thế các dải hiện ra.

Bài báo ra ngay trong năm ấy, và có cả một lí thuyết [@martinsynge1941]. Các kĩ sư đếm xem một tháp chưng cất đáng giá bao nhiêu bước lí tưởng, và gọi mỗi bước là một đĩa. Martin đếm ống thuỷ tinh của mình theo cùng cách ấy. Hai người cùng nhận Giải Nobel Hoá học năm 1952 [@ettre2001].

::: definition def:f7-06-theoretical-plate (Đĩa lí thuyết) {lean="none: a term of laboratory work"}
Một **đĩa lí thuyết** là một đoạn cột trong đó một chất phân chia một lần giữa chất lỏng chuyển động và phần đứng yên. Số đĩa là con số đo độ nhọn của các đỉnh: $N = (V/\sigma)^2$, trong đó $V$ là thể tích rửa giải của một đỉnh và $\sigma$ là độ lệch chuẩn của đỉnh ấy tính theo thể tích. Với độ rộng $w$ ở đáy của đỉnh, vào khoảng $4\sigma$, cùng con số ấy là $N = 16 (V/w)^2$.
:::

Bạn không thể tìm thấy cái đĩa nào trong ống. Con số chỉ nói rằng cột làm việc tốt ngang một chồng $N$ bước lí tưởng. Một đỉnh ở 10,0 mL với độ rộng ở đáy 0,8 mL có $N = 16 \times (10.0/0.8)^2 = 2500$ đĩa. Cách đếm này chỉ công bằng khi chất lỏng giữ nguyên trong suốt lần chạy.

::: check chk:f7-06-race-longer
Một cuộc đua 100 bước có khoảng cách 10 ô và độ tản 5 ô. Sau 900 bước, khoảng cách và độ tản là bao nhiêu?
:::

## Những điều cần hỏi ở mọi cột

*Đo cái gì?* Ánh sáng bị thiếu, theo thể tích. *Phải giả định điều gì?* Rằng không phân tử nào vỡ hay vón lại trên đường đi, và lần chạy thứ hai sẽ cho cùng bức tranh. *Nó hỏng ra sao?* Hai loại rời đi cùng nhau, hoặc một protein ở lại trên hạt mãi mãi và không ai thấy nó. *Người đọc nên đòi xem gì?* Toàn bộ sắc ký đồ, từ giọt đầu đến giọt cuối, cùng một bản gel hay một phép thử cho những cốc đã được dùng. Một hình bắt đầu từ 9 mL có thể giấu một đỉnh lớn ở 8 mL, nơi các khối vón đi ra.
