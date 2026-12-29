---
title: Một lần hay nhiều lần
source: content/L1-ecology/05-life-histories/04-breed-once-or-many-times.md
source_hash: "0c46f266"
translator: agent:l1-ch05
reviewed_by: ""
---

Ở một con suối nước trong, xa biển, hai con cá hồi đỏ (*Oncorhynchus nerka*) giữ chỗ của mình, thân đỏ, gầy và rách vây. Con cái dùng đuôi đào một hố trong sỏi, đẻ, rồi lấp trứng lại. Vài ngày sau cả hai đều chết, và xác chúng nằm trên đá. Con cái của cả năm loài cá hồi Thái Bình Dương ở Bắc Mĩ sinh sản một lần trong đời [@fisher2026].

Ở một con sông châu Âu, một phần cá hồi Đại Tây Dương trở lại biển sau khi đẻ, kiếm ăn, rồi quay về. Hai loài cá họ hàng, vì sao một loài dồn tất cả vào một mùa?

Các nhà sinh học gọi một sinh vật sinh sản một lần rồi chết là *semelparous*, và một sinh vật có thể sinh sản nhiều lần là *iteroparous*. Phần lớn động vật đã có tên sinh sản nhiều lần. Một bài tổng quan năm 2026 đếm được khoảng 5 000 loài động vật được biết là sinh sản một lần, trong khoảng một triệu loài đã có tên, tức nửa phần trăm [@fisher2026].

## Một câu đố từ năm 1954

Bạn có thể nghĩ rằng sinh sản nhiều lần phải tốt hơn nhiều. Năm 1954, Lamont Cole dùng một phép tính nhỏ để cho thấy cái lợi có thể rất bé [@cole1954; @hughes2017]. Hãy lấy hai loại sinh vật bịa ra, không gặp tai nạn nào và con nào cũng trưởng thành sau một năm. Loại thứ nhất có 3 con rồi chết. Loại thứ hai mỗi năm có 2 con và sống tiếp.

| Năm | Sinh sản một lần, 3 con | Sinh sản mỗi năm, 2 con |
| --- | --- | --- |
| 0 | 1 | 1 |
| 1 | 3 | 2 + 1 = 3 |
| 2 | 9 | 6 + 3 = 9 |
| 3 | 27 | 18 + 9 = 27 |

Hai cột giống nhau. Bố mẹ sống tiếp được tính là một cá thể ở năm sau, và một đứa con thêm cũng vậy. Vậy một cuộc đời dài bao nhiêu cũng chỉ đáng giá bằng *một* con thêm trong lứa duy nhất. Một con cá có hàng nghìn trứng hẳn dễ tìm được thức ăn cho một quả nữa. Thế thì vì sao không phải mọi sinh vật đều sinh sản một lần rồi chết?

## Đưa cái chết trở lại

Phép tính trên bỏ quên cái chết. Eric Charnov và William Schaffer đưa nó trở lại năm 1973 [@charnov1973; @hughes2017]. Gọi $s_j$ là xác suất một con non sống qua năm đầu tiên, và $s_a$ là xác suất một con trưởng thành sống đến mùa sinh sản sau. Loại thứ nhất có $B$ con một lần. Loại thứ hai có $m$ con mỗi năm.

Sau một năm, một bố mẹ của loại thứ nhất đã để lại $s_j B$ con trưởng thành. Một bố mẹ của loại thứ hai đã để lại $s_j m$ con trưởng thành, và với xác suất $s_a$ chính nó vẫn còn đó. Hai loại ngang nhau khi

$$ s_j B = s_j m + s_a. $$

Chia hai vế cho $s_j$ và chuyển $m$ sang trái:

$$ B - m = \frac{s_a}{s_j}. $$

Số con thêm đủ bù cho cái chết bằng xác suất sống sót của một con trưởng thành chia cho xác suất sống sót của một con non. Trường hợp của Cole có $s_a = s_j = 1$, và câu trả lời là 1, như trong bảng.

::: example ex:l1-05-break-even (Cần thêm bao nhiêu con?)
@fig:l1-05-once-or-many cho thấy ba trường hợp với số bịa ra. Trường hợp A là của Cole: $1/1 = 1$ con thêm.

Trường hợp B là con trưởng thành ở nơi an toàn, con non gặp nguy hiểm: $s_a = 0.8$ và $s_j = 0.1$. Nó cần $0.8/0.1 = 8$ con thêm. Với $m = 5$, lứa duy nhất phải có 13 con. Hãy thử lại: $0.1 \times 13 = 1.3$ ở một phía, và $0.1 \times 5 + 0.8 = 1.3$ ở phía kia.

Trường hợp C là con trưởng thành gặp nguy hiểm, con non khá an toàn: $s_a = 0.2$ và $s_j = 0.4$. Nó cần $0.2/0.4 = 0.5$ con thêm. Một bố mẹ được thêm một con nhờ bỏ quãng đời về sau thì có lợi hơn nếu sinh sản một lần.
:::

::: figure fig:l1-05-once-or-many {fig=l1-05-once-or-many width=1 alt="Hai hình. Hình a, hai đời sống vẽ thành đường thời gian: con cá phía trên có một đống trứng lớn và nằm chết bên cạnh; con cá phía dưới có ba đống nhỏ và sống tiếp sau hai đống đầu. Hình b: một đường thẳng đi lên từ gốc toạ độ. Trục dưới là xác suất một con trưởng thành sống qua một năm chia cho xác suất ấy của một con non, trục bên trái là số con thêm. Phía trên đường, sinh sản một lần để lại nhiều hơn, phía dưới là sinh sản nhiều lần. Các chấm trên đường: C ở 0,5, A ở 1 và B ở 8."}
Một lần hay nhiều lần. (a) Hai đời sống dưới dạng hình vẽ: một lứa lớn rồi chết, hoặc vài lứa nhỏ hơn. (b) Đường thẳng của mô hình. Một bố mẹ được thêm nhiều con hơn mức của đường thẳng sẽ để lại nhiều con cháu hơn khi sinh sản một lần. Các chấm là ba trường hợp bịa ra trong bài.
:::

Nói bằng lời: khi con trưởng thành hay chết dù chúng làm gì, dồn sức một lần là có lợi. Khi con trưởng thành an toàn còn con non gặp nguy hiểm, bố mẹ ở lại và thử lần nữa là có lợi.

## Cá, những cây thảo khổng lồ và một loài trúc

Điều này nói gì về cá hồi? Hãy nhìn đường về. Những loài cá hồi sinh sản một lần dùng hơn 70 phần trăm năng lượng dự trữ cho đường đi và việc sinh sản. Ở những loài sinh sản lại, con số này dưới 60 phần trăm. Những quần thể có đường dài đến bãi sỏi thì sinh sản một lần, còn những quần thể sinh sản lại có đường ngắn [@fisher2026]. Một chặng ngược dòng dài và vất vả làm $s_a$ giảm: ít con cá trở lại được lần thứ hai dù chúng có giữ lại phần dự trữ. Điều này hợp với quy tắc, nhưng nó là phép so sánh giữa những loài khác nhau ở nhiều điều.

Ranh giới giữa hai loại không sắc nét. Một vài con cá hồi Chinook, loài phần lớn sinh sản một lần, đã sinh sản thêm trong hai hoặc ba mùa nữa [@hughes2017]. Ở những loài thú có túi nhỏ thuộc chi *Antechinus*, mọi con đực chết sau vài tuần giao phối, còn con cái có thể sống tiếp [@fisher2026].

Thực vật cho một thí nghiệm tự nhiên thứ hai. Trên núi Kenya, cây *Lobelia telekii* khổng lồ ra hoa một lần rồi chết, còn loài họ hàng *Lobelia deckenii* ra hoa nhiều lần. Truman Young đếm số cây chết ở đó. Theo một bài tổng quan về sau, cả cây trưởng thành lẫn cây con của loài ra hoa một lần đều chết nhiều hơn [@hughes2017]. Nguy cơ cao hơn ở cây trưởng thành là điều mô hình chờ đợi. Nguy cơ cao hơn ở cây con tác động theo chiều ngược lại, nên phải biết tỉ số, và hai loài chỉ là một phép so sánh.

Cây trúc của @fig:l1-05-life-lines là một trường hợp khó hơn. Một dạng của trúc đen, *Phyllostachys nigra* var. *henonis*, ở Nhật Bản ra hoa khoảng 120 năm một lần, và năm 2020 nó lại bắt đầu. Trong một khóm, hơn 80 phần trăm số thân ra hoa, không tìm thấy hạt nào, và sau ba năm mọi thân đều chết [@yamada2023]. Không mô hình nào ở đây giải thích được con số 120 năm.

::: check chk:l1-05-safe-adults
Một con đập đổ xuống, và đường đến bãi sỏi trở nên ngắn và an toàn. Xác suất nào trong hai xác suất thay đổi, và bây giờ mô hình ủng hộ loại cá nào?
:::
