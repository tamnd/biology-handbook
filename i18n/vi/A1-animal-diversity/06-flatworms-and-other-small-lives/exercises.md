---
title: Bài tập
source: content/A1-animal-diversity/06-flatworms-and-other-small-lives/exercises.md
source_hash: "5e78ef2c"
translator: agent:a1-ch06
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Khi một bài nói về oxygen, hãy vẽ cơ thể thành một tấm và đánh dấu quãng đường từ da vào giữa.

::: exercise exr:a1-06-who-is-it {level=1 kind=context}
Năm cái nhãn đã rơi khỏi năm cái lọ. Các ghi chú trong lọ viết:

1. "Dẹt, ba lớp, không có khoang, ruột có một lỗ mở, hai mắt."
2. "Một dải dẹt gồm nhiều miếng, bốn giác bám ở phía trước, không có ruột."
3. "Mềm và dài, có miệng và hậu môn, một cái ống nằm trong bao ở phía trên ruột."
4. "Một phần sáu milimét, vảy trên lưng, lông ở bụng, hai ống keo."
5. "Nửa milimét, một vành lông, hàm ở trong hầu."

Hãy gọi tên nhóm của mỗi con. Hai con nào trong số đó thuộc cùng một nhánh?
:::

::: exercise exr:a1-06-glide-time {level=1 kind=computation}
Một con planaria dài \qty{10}{mm} trượt với tốc độ \qty{1.21}{mm/s}. Một con giun không có lông mao làm việc bò với tốc độ \qty{0.40}{mm/s} [@patelking2016].

1. Mỗi con cần bao lâu để đi qua một cái đĩa \qty{30}{cm}?
2. Trong một phút, con giun thứ nhất đi được bao nhiêu lần chiều dài của chính nó?
3. Bấy nhiêu lần chiều dài của chính bạn là bao nhiêu mét, nếu bạn cao \qty{1.6}{m}?
:::

::: exercise exr:a1-06-one-face {level=1 kind=computation}
Hãy lấy các con số của @ex:a1-06-one-worm.

1. Một con giun dẹp nằm sát trên đá đến mức không có oxygen nào đến từ phía dưới. Độ dày lớn nhất của nó là bao nhiêu?
2. Cũng con giun ấy dày \qty{0.3}{mm}. Ở bụng nó còn lại phần nào của lượng oxygen ở da lưng?
3. Nó nhấc các mép lên, và nước chảy bên dưới nó. Bây giờ ở giữa còn lại phần nào?
:::

::: exercise exr:a1-06-squeeze-the-sheath {level=1 kind=computation}
Đây là một ví dụ với các con số được đặt ra. Bao vòi của một con giun vòi là một cái ống dài \qty{40}{mm}. Khoảng trống trong nó có diện tích mặt cắt \qty{1.0}{mm^2}. Các cơ bóp nó còn \qty{0.9}{mm^2}.

1. Bao nhiêu dịch phải nhường chỗ?
2. Phần vòi ở bên ngoài có diện tích mặt cắt \qty{0.2}{mm^2}. Nó phóng ra xa bao nhiêu?
3. Nó sẽ ra xa bao nhiêu nếu trong cú phóng \qty{1}{mm^3} dịch thoát qua một lỗ thủng ở bao?
:::

::: exercise exr:a1-06-five-species {level=2 kind=data}
Năm loài planaria nước ngọt đã được đo ở khoảng \qty{15}{°C}. Bảng cho biết lượng oxygen mà mỗi gam giun dùng trong một giờ [@sluys2019].

| Loài | Mức dùng oxygen, micrôlít |
| --- | --- |
| *Crenobia alpina* | 240 |
| *Polycelis felina* | 199 |
| *Dugesia gonocephala* | 170 |
| *Polycelis nigra* | 135 |
| *Schmidtea polychroa* | 116 |

1. Giới hạn của *Dugesia gonocephala* là 0,86 mm. Hãy tính giới hạn của bốn loài kia mà không dùng công thức dài. Hãy dùng tỉ số và căn bậc hai.
2. Mức dùng của loài đầu gấp khoảng hai lần mức dùng của loài cuối. Giới hạn của nó có nhỏ bằng một nửa không?
3. *Crenobia alpina* sống trong các mạch nước lạnh. Hãy nêu hai cách mà cái lạnh có thể làm giới hạn lớn hơn, và nói mỗi cách làm thay đổi chữ nào trong công thức.
:::

::: exercise exr:a1-06-ten-millimetres-more {level=2 kind=data}
Đây là năm trong 52 con giun của bộ số liệu `planarian-size` [@thommen2019].

| Chiều dài, mm | Diện tích, milimét vuông | Khối lượng khô, mg |
| --- | --- | --- |
| 3,98 | 2,42 | 0,060 |
| 7,43 | 7,34 | 0,430 |
| 11,69 | 17,01 | 1,599 |
| 15,86 | 31,38 | 4,687 |
| 20,37 | 36,50 | 4,347 |

1. Hãy tính độ dày của mỗi con như trong @ex:a1-06-thickness-of-a-worm.
2. Chiều dài và độ dày tăng theo thừa số nào từ con thứ nhất đến con thứ ba? Còn từ con thứ tư đến con cuối?
3. Phần nào của lượng oxygen đến được giữa con giun thứ tư, với giới hạn 0,86 mm?
4. Từ hai hàng cuối, một người bạn kết luận rằng planaria mỏng đi khi về già. Còn thiếu điều gì?
:::

::: exercise exr:a1-06-a-round-worm {level=2 kind=derivation}
Một con giun dài mình tròn có bán kính $R$ nhận oxygen qua toàn bộ da. Hãy theo năm bước của @der:a1-06-greatest-thickness.

1. Một đoạn có bán kính $r$ và chiều dài $L$ dùng bao nhiêu oxygen trong một giây? Lượng ấy đi vào qua diện tích nào?
2. Hãy chứng tỏ rằng ở khoảng cách $r$ từ chính giữa, độ dốc của oxygen là $m r/(2D)$.
3. Hãy dùng độ dốc trung bình để chứng tỏ rằng đường kính lớn nhất là $\sqrt{16Dc/m}$.
4. Một con giun tròn mình có thể dày gấp bao nhiêu lần một tấm? Hãy giải thích lí do trong một câu không có công thức.
:::

::: exercise exr:a1-06-growing-worm {level=2 kind=computation}
Một con planaria lớn dùng ít oxygen hơn một con nhỏ cho mỗi miligam. Ở *Schmidtea mediterranea*, mức dùng cho mỗi miligam giảm theo khối lượng luỹ thừa trừ một phần tư [@thommen2019].

1. Một con giun có khối lượng gấp 16 lần con kia. Tỉ số giữa mức dùng cho mỗi miligam của chúng là bao nhiêu?
2. Độ dày lớn nhất thay đổi theo thừa số nào?
3. Một cơ thể giữ nguyên hình dạng dày lên theo thừa số $16^{1/3} = 2.5$. Mức dùng thấp hơn có bù được điều đó không?
4. Vậy một con giun cứ lớn lên mãi phải làm gì?
:::

::: exercise exr:a1-06-water-loses-air {level=2 kind=context}
Hãy đoán trước khi tính. Ba con giun dẹt có mức dùng oxygen của *Dugesia* dày 0,2, 0,5 và 0,8 mm. Oxygen trong nước của chúng giảm từ \qty{21}{kPa} xuống \qty{10.5}{kPa} rồi xuống \qty{5.25}{kPa}.

1. Phần giữa của các con giun hết oxygen theo thứ tự nào?
2. Hãy tính độ dày lớn nhất ở mỗi áp suất trong ba áp suất. Con giun nào gặp khó khăn ở bước nào?
3. *Macrostomum lignano* dùng oxygen với tốc độ đều cho đến khoảng 1,4 kPa (@ev:a1-06-less-oxygen). Nó giống con nào nhất trong ba con giun?
:::

::: exercise exr:a1-06-read-the-rescue {level=2 kind=context}
Hãy nhìn lại thí nghiệm của @ev:a1-06-one-cell. Có ba điều đã không xảy ra. Với mỗi điều, hãy nói bạn sẽ kết luận gì nếu nó xảy ra.

1. Những con giun không được ghép cũng có tế bào đang phân chia sau sáu ngày.
2. Những con giun được cứu mang DNA của vật chủ.
3. Các cụm lớn lên, nhưng chúng gồm tế bào da và không có gì khác.
:::

::: exercise exr:a1-06-count-on-the-fork {level=2 kind=context}
Hãy dùng hai cái cây của @fig:a1-06-fork. Phần lớn sao biển và giun quả sồi, côn trùng, ốc và động vật có xương sống có ruột với hai lỗ mở. *Xenoturbella* và hải quỳ có một. Hãy để giun dẹp ra ngoài: chúng đã mất lỗ mở thứ hai trên một dòng của riêng chúng.

1. Tổ tiên chung của mọi động vật trong cây có một lỗ mở. Bạn cần bao nhiêu thay đổi theo địa chỉ một?
2. Bạn cần bao nhiêu thay đổi theo địa chỉ hai?
3. Con số nhỏ hơn có giải quyết được câu hỏi không? Hãy nêu một lí do cho mỗi câu trả lời.
:::

::: exercise exr:a1-06-judge-the-memory {level=2 kind=context}
Một trang web viết: "Các nhà khoa học cắt đầu những con giun, và những cái đầu mới nhớ hết mọi thứ. Kí ức không nằm trong não." Hãy so sánh với các con số trong @sec:a-body-from-one-cell. Hãy tìm ba lỗi. Rồi viết hai câu mà các tác giả của nghiên cứu có thể kí tên.
:::

::: exercise exr:a1-06-design-thin-water {level=3 kind=context}
Có phải ít oxygen giữ cho planaria mỏng? Hãy thiết kế một thí nghiệm với một loài được nuôi trong phòng thí nghiệm. Hãy nêu các nhóm, số con giun, bạn đo gì và làm sao có được độ dày mà không giết con giun. Hãy nêu hai đối chứng. Hãy nói kết quả nào sẽ ủng hộ ý tưởng, kết quả nào sẽ chống lại nó, và điều gì khác có thể thay đổi khi oxygen thay đổi. Các con vật phải sống khoẻ.
:::

::: exercise exr:a1-06-how-rare-is-a-male {level=3 kind=derivation}
Không ai tìm được một con đực đã xác nhận trong 500 000 con trùng bánh xe bdelloid. Con đực phải hiếm đến đâu?

1. Gọi $p$ là phần của con đực. Hãy viết xác suất để $N$ con vật lấy ngẫu nhiên không có con đực nào.
2. Với $p$ nào thì xác suất này bằng 0,05, khi $N = 500{,}000$? Bạn có thể dùng việc $(1-p)^N$ gần bằng $e^{-pN}$ và $e^{-3} = 0.05$.
3. Hãy nói trong một câu cuộc tìm kiếm cho thấy điều gì và không cho thấy điều gì. "Lấy ngẫu nhiên" đòi hỏi gì ở những người đi tìm?
:::

::: exercise exr:a1-06-one-gram-without-blood {level=3 kind=estimation}
Hãy lên kế hoạch cho một con vật nặng một gam, không có máu, không có mang và không có tim, sống trong nước no không khí với mức dùng oxygen của *Dugesia*.

1. Hãy cho nó hình dạng một tấm dày \qty{0.5}{mm}. Diện tích của nó nhìn từ trên là bao nhiêu? Hãy so sánh với một vật mà bạn biết.
2. Hãy cho nó hình dạng một sợi tròn dày \qty{1}{mm}. Nó dài bao nhiêu?
3. Ruột của nó cũng phải đến được mọi tế bào. Hãy vẽ sơ đồ ruột cho cả hai hình dạng.
4. Con vật đang sống nào gần với mỗi hình dạng? Ngoài oxygen, tấm của bạn gặp những khó khăn nào trong đời khi sống ở suối?
:::
