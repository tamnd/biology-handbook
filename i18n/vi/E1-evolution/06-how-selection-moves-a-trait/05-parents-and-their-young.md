---
title: Bố mẹ và con của chúng
source: content/E1-evolution/06-how-selection-moves-a-trait/05-parents-and-their-young.md
source_hash: 2cec3b1d
translator: agent:e1-ch06
reviewed_by: ""
---

Hãy trở lại với Hopkins và 163 bắp ngô của ông. Ông không nhìn thấy một allele nào, và không có cách nào đếm các bản sao. Ông có một danh sách các con số, lượng dầu trong mỗi bắp, và ông chọn 24 bắp ở đầu danh sách. Thứ mà một nhà chọn giống đo được là tính trạng của bố mẹ và tính trạng của con. Mục này biến mỗi thứ trong hai thứ đó thành một con số.

## Bạn đã chọn mạnh đến đâu?

Lấy mười cây đậu, một ví dụ với các con số bịa ra. Chiều dài quả trung bình của mỗi cây, tính bằng xentimét, là
$$ 7,\ 8,\ 9,\ 9,\ 10,\ 10,\ 11,\ 11,\ 12,\ 13. $$
Mười số này cộng lại bằng 100, nên trung bình là 10. Ta viết $z$ cho giá trị của tính trạng ở một cá thể, và $\bar{z}$ cho trung bình của nó trên tất cả. Bạn chỉ giữ hạt của hai cây tốt nhất, 12 và 13. Trung bình của các bố mẹ được chọn là 12,5. Khoảng cách giữa 12,5 và 10 nói lên bạn đã chọn mạnh đến đâu.

::: definition def:e1-06-selection-differential (Chênh lệch chọn lọc) {lean="none: a name for a difference of two means, used in prop:e1-06-breeders-equation"}
**Chênh lệch chọn lọc** $S$ là trung bình của tính trạng ở những cá thể trở thành bố mẹ, trừ đi trung bình của tính trạng ở mọi cá thể trước chọn lọc. Nó có đơn vị của tính trạng.
:::

Ở đây $S = 12.5 - 10 = 2.5$, tính bằng xentimét. Nếu bạn giữ bốn cây tốt nhất, 11, 11, 12 và 13, trung bình của chúng sẽ là 11,75 và $S$ chỉ còn 1,75. Phần làm bố mẹ càng nhỏ thì $S$ càng lớn. Khi mọi cá thể đều thành bố mẹ, $S$ bằng 0.

Trong tự nhiên không ai chọn cả, nhưng con số này vẫn mang cùng ý nghĩa. Hãy lấy trung bình trước một mùa khô và trung bình của những con chim sống đến lúc sinh sản. Nếu một số bố mẹ để lại nhiều con hơn, hãy tính mỗi bố mẹ một lần cho mỗi đứa con của nó.

## Con có theo bố mẹ không?

Quả của vụ sau có dài trung bình 12,5 không? Hãy nghĩ vì sao một cây lại có quả dài. Một phần lí do là các allele của nó. Một phần khác là [[environmental-variation]]: một góc nhiều nắng, một cái rễ gặp nhiều nước hơn. Các allele đi vào hạt. Góc nắng thì không. Khi chọn những quả dài nhất, bạn chọn cả allele tốt *lẫn* may mắn, và chỉ thứ đầu tiên đến được với đời con.

Bao nhiêu phần của khoảng cách đến được với đời con là câu hỏi dành cho phép đo. Hãy lấy nhiều gia đình. Với mỗi gia đình, đánh dấu một điểm: trung bình của bố và mẹ trên trục ngang, giá trị của con trên trục đứng. Rồi vẽ đường thẳng nằm gần mọi điểm nhất. *Độ dốc* của nó cho biết con thay đổi bao nhiêu, tính trung bình, khi trung bình của bố mẹ thay đổi một đơn vị.

- Độ dốc 1: bố mẹ cao hơn trung bình 2 cm có con cao hơn trung bình 2 cm. Con theo bố mẹ hoàn toàn.
- Độ dốc 0: đường nằm ngang. Con có cùng một trung bình, dù bố mẹ ra sao.
- Độ dốc 0,4: bố mẹ cao hơn trung bình 2 cm có con cao hơn trung bình 0,8 cm.

Độ dốc này là [[heritability>]] của tính trạng. Tập G1, Chương 15, đã gặp hệ số di truyền như phần biến dị của một tính trạng đến từ các gene, và Tập G10 cho thấy hai cách nói ấy gắn với nhau ra sao. Nói chính xác hơn, độ dốc tính phần biến dị mà bố mẹ truyền được cho con. Kí hiệu thường dùng là $h^2$, đọc là "h bình phương". Hãy coi nó là một kí hiệu liền cho một con số nằm giữa 0 và 1.

Vì sao dùng độ dốc mà không dùng độ cao của đường thẳng? Vì độ dốc so sánh các gia đình với nhau. Nếu cả vụ gặp một năm mưa nhiều, mọi cây con đều cao hơn, đường thẳng dịch lên, còn độ dốc giữ nguyên.

## Một đàn vật do chương trình tạo ra

Số liệu thật về bố mẹ và con có nhiều chỗ rắc rối nhỏ, nên trước hết hãy nhìn một đàn vật do chương trình tạo ra. Mô phỏng `breeder` cho mỗi con vật một giá trị gồm hai phần, một phần từ gene và một phần từ môi trường. Hệ số di truyền được đặt bằng 0,5. Mục sau mô tả chương trình này. @fig:e1-06-parents-and-young cho thấy các con vật và gia đình của chúng.

::: figure fig:e1-06-parents-and-young {fig=e1-06-parents-and-young width=1 alt="Hai đồ thị về các con vật mô phỏng. Đồ thị a: biểu đồ cột giá trị của 500 con vật, một ngọn đồi quanh 0, từ khoảng âm 3 đến 3. 100 con có giá trị lớn nhất, ở đầu bên phải, được tô làm bố mẹ. Hai đường đứng đánh dấu trung bình của tất cả, 0, và trung bình của bố mẹ, 1,36; một mũi tên giữa hai đường ghi chữ S. Đồ thị b: một đám 300 điểm, giá trị của con theo trung bình của bố và mẹ, với một đường thẳng đi lên có độ dốc 0,54."}
Dữ liệu mô phỏng từ chương trình `breeder`. Đơn vị là độ lệch chuẩn của tính trạng. (a) Trong 500 con vật, 100 con đứng đầu trở thành bố mẹ. Khoảng cách giữa hai trung bình là $S = 1.36$. (b) Trong 300 gia đình không qua chọn lọc, đường thẳng qua đám điểm có độ dốc 0,54. Hệ số di truyền trong chương trình là 0,5.
:::

Đơn vị trong hình là *độ lệch chuẩn*, cỡ thường gặp của khoảng cách từ một cá thể đến trung bình. Giá trị 2 là cao hơn trung bình nhiều, và ít con vật đạt tới.

Hãy nhìn đám điểm trong đồ thị bên phải. Con của những bố mẹ cùng một kiểu khác nhau nhiều, vì mỗi con nhận một lần xáo trộn allele mới và một môi trường mới. Đường thẳng vẫn đi lên. Độ dốc của nó ra 0,54 với sai số chuẩn 0,08, nên 300 gia đình là đủ để phân biệt 0,5 với 0 nhưng không đủ để phân biệt với 0,6.

## Điều mà hệ số di truyền không nói

Francis Galton đo bố mẹ và con ở người trong thập niên 1880 và thấy một đường thẳng như thế với độ dốc nhỏ hơn 1. Con của những bố mẹ cao thì cao hơn trung bình, nhưng không cao hơn nhiều như bố mẹ [@galton1889]. Một con số như thế rất dễ bị đọc sai.

Thứ nhất, hệ số di truyền thuộc về một *quần thể trong điều kiện của nó*, không thuộc về một cá thể. Thứ hai, nó có thể thay đổi. Hãy trồng đậu trên một thửa ruộng đồng đều, phần đến từ môi trường co lại, nên độ dốc tăng, dù allele vẫn như cũ. Thứ ba, hệ số di truyền bên trong mỗi nhóm của hai nhóm không nói gì về nguyên nhân của khác biệt *giữa* hai nhóm. Có thể một nhóm đã được đất tốt hơn.

Trong phép đo cũng có một cái bẫy. Bố mẹ và con thường có chung nhiều thứ hơn là allele. Chim có lãnh thổ nhiều thức ăn lớn to, và chim con của chúng cũng vậy, vì thức ăn. Khi đó các điểm cùng đi lên, và độ dốc cao hơn thực tế. Một nghiên cứu cẩn thận chuyển trứng giữa các tổ, hoặc so sánh những con họ hàng lớn lên ở nơi khác nhau.

::: check chk:e1-06-find-s
Tám con bò cho 18, 20, 22, 24, 24, 26, 28 và 30 lít sữa mỗi ngày. Một người nông dân chỉ lấy hai con tốt nhất làm giống. Hãy tìm $\bar{z}$ và $S$.
:::

::: check chk:e1-06-slope-from-points
Ba nhóm gia đình có bố mẹ với giá trị trung bình 8, 10 và 12, và con với giá trị trung bình 9,4, 10 và 10,6. Độ dốc của đường thẳng là bao nhiêu, và nó cho nhà chọn giống biết điều gì?
:::
