---
title: Công được trả bằng một phosphate
source: content/M2-metabolism/02-atp-pays-for-work/06-work-paid-with-a-phosphate.md
source_hash: "c8668699"
translator: agent:m2-ch02
reviewed_by: ""
---

Glutamate làm cho nước canh có vị ngọt thịt. Glutamine là glutamate với một thay đổi nhỏ, và nó gần như không có vị gì. Ở chỗ glutamate có một oxygen nơi cuối mạch bên, glutamine có $\mathrm{NH_2}$. Tế bào làm chất này từ chất kia với ammonia, vì glutamine là một trong hai mươi amino acid của protein.

Để mặc thì phản ứng này hầu như không đi:

<!-- bhb:allow U003,U004 the circle after the prime marks a standard value, not degrees -->
$$ \text{glutamate} + \mathrm{NH_4^+} \rightarrow \text{glutamine} + \mathrm{H_2O}, \qquad \Delta G'^{\circ} = \qty{+14.3}{kJ/mol}. $$ {#eq:m2-02-glutamine-uphill}

Con số này đến từ phản ứng ngược, mà Theodor Benzinger và các đồng nghiệp theo dõi tới khi nó nằm yên ở pH 7 và \qty{25}{°C} [@benzinger1959]. Lên dốc 14, trong khi có sẵn một phân tử rơi xuống 30. Cộng lại, tổng là $+14.3 - 30.5 = -16.2$ kilôjun trên mol. Đó là [[energy-coupling|sự ghép cặp năng lượng]] mà bạn đã biết từ Tập F2. Trên giấy thì được. Nhưng *bằng cách nào*? Một tế bào tách ATP ở góc này và nối glutamate với ammonia ở góc kia thì ấm lên, chỉ thế thôi.

## Vì sao nhiệt không trả công được

Nhiệt làm được công khi nó chảy từ chỗ nóng sang chỗ lạnh. Một máy hơi nước có lò lửa và có chỗ làm nguội. Tế bào không có cả hai. Một đốm ấm cỡ một enzyme lan ra nước xung quanh trong chưa tới một phần triệu giây. Cả tế bào ở cùng một nhiệt độ, và ở đó không bánh xe nào quay.

Một hỗn hợp ấm hơn một chút cũng chẳng giúp gì. Hơi ấm làm phản ứng nằm yên nhanh hơn, nhưng nó chỉ dời điểm nằm yên đi một chút.

Vậy ATP và glutamate phải gặp nhau. Năng lượng tự do được chuyển sang khi *một phân tử tham gia vào cả hai phản ứng*.

## Hai bước trên một enzyme

Enzyme glutamine synthetase làm việc đó trong hai bước (RHEA:16169) [@bansal2022]. @fig:m2-02-two-steps vẽ các phân tử ở lúc trước, lúc giữa và lúc sau.

::: mechanism mech:m2-02-two-steps (Glutamine từ glutamate, với một phosphate làm trung gian)
1. ATP và glutamate nằm cạnh nhau trong trung tâm hoạt động. Mạch bên của glutamate kết thúc bằng một carboxylate, $\mathrm{-COO^-}$, và ammonia không đuổi được oxygen nào ra khỏi đó. Một trong các oxygen của nó tấn công phosphorus cuối của ATP.
2. Phosphate đã chuyển sang. Còn lại ADP, và glutamate mang một phosphate trên mạch bên: γ-glutamyl phosphate. Ammonia tấn công carbon đang giữ phosphate. Giờ việc này dễ, vì điện tích đã mất, và phosphate là một [[leaving-group|nhóm rời]] tốt.
3. Phosphate rời đi, và mang theo oxygen vốn thuộc về glutamate. Glutamine, ADP và phosphate đi ra tế bào.

::: figure fig:m2-02-two-steps {fig=m2-02-two-steps width=1 alt="Ba khung với các công thức cấu tạo. Ở a, glutamate với carboxylate ở mạch bên và một đồng xu ATP ba chấm. Ở b, mạch bên mang một phosphate qua một trong các oxygen của nó, oxygen này được đánh dấu, và đồng xu có hai chấm: ADP. Ammonia đi tới carbon theo một mũi tên cong. Ở c, glutamine với một amide ở chỗ của oxygen, và một phosphate tự do giữ oxygen được đánh dấu."}
Hai bước xuống dốc thay cho một bước lên dốc. Carbon bị thay đổi và oxygen của glutamate được đánh dấu. Ở c, oxygen được đánh dấu đã đi theo phosphate, và điều này kiểm tra được. Phần khung của amino acid được vẽ gọn thành R.
:::
:::

Bước thứ nhất biến glutamate thành một phân tử đứng *cao hơn* glutamine. Tế bào không đẩy glutamate lên dốc bằng nhiệt. Nó dựng một phân tử khác, và từ phân tử ấy đường đi xuống.

## Làm sao ta biết

Vẫn có thể việc cắt và việc nối xảy ra trong cùng một nhịp, hoặc ATP làm một việc khác trên enzyme, chẳng hạn bẻ cong nó. Bạn sẽ tìm ra bằng cách nào? Trong phản ứng, một oxygen của glutamate bị mất đi. Nếu ammonia đuổi thẳng nó ra, nó sẽ nằm trong nước. Nếu ATP đặt phosphate của mình lên glutamate trước, nó sẽ nằm trong phosphate.

::: evidence ev:m2-02-oxygen-goes-with-phosphate (Đi theo oxygen)
*Câu hỏi.* Phosphate của ATP có chạm vào glutamate trên đường tới glutamine không?

*Phương pháp.* Năm 1956, Paul Boyer, O. J. Koeppe và W. W. Luchsinger lấy glutamate có một [[isotope|đồng vị]] nặng của oxygen, oxygen-18, ở mạch bên. Nhóm cho enzyme làm việc với ATP và ammonia, rồi tìm oxygen nặng trong các sản phẩm [@boyer1956].

*Đối chứng.* Trong nước không có thêm oxygen nặng. Vì thế oxygen nặng trong phosphate chỉ có thể đến từ glutamate, không từ nơi nào khác.

*Kết quả.* Oxygen nặng xuất hiện trong phosphate.

*Loại trừ.* Ý nghĩ rằng oxygen ra đi dưới dạng nước. Một phosphate giữ một oxygen của glutamate thì phải từng liên kết với glutamate.

*Còn bỏ ngỏ.* Nó không cho thấy trạng thái liên kết ấy sống được chút thời gian nào. Hai sự kiện vẫn có thể xảy ra trong cùng một nhịp.
:::

Nghi ngờ cuối cùng bị gỡ bằng một cái bẫy.

::: evidence ev:m2-02-caught-phosphate (Bắt lấy chất trung gian)
*Câu hỏi.* Có lúc nào glutamate mang phosphate ngồi trên enzyme, trước khi ammonia tới không?

*Phương pháp.* Bỏ ammonia ra. Jon Todhunter và Daniel Purich trộn enzyme của *E. coli* với ATP, một ion kim loại và glutamate mang carbon phóng xạ. Rồi hai người thêm sodium borohydride. Chất này biến một carbon đang mang phosphate thành alcohol, và để yên một carboxylate thường [@todhunter1975].

*Đối chứng.* Borohydride với glutamate tự do không cho alcohol như thế.

*Kết quả.* Hai người tìm thấy alcohol phóng xạ. Số phân tử của nó nhiều hơn số phân tử enzyme.

*Loại trừ.* Ý nghĩ rằng glutamate và ammonia nối nhau trong một nhịp, không có chặng dừng trên đường. Không có ammonia, vậy mà bước thứ nhất vẫn đã được làm, hết lần này tới lần khác.

*Còn bỏ ngỏ.* Một enzyme thiếu cơ chất thứ hai có thể nán lại ở chỗ mà trong tế bào nó vội đi qua.
:::

Gần như mọi công được trả trong tế bào đều theo khuôn này. Trước hết một phosphate, hoặc mảnh lớn hơn của ATP có AMP, đi tới phân tử cần thay đổi. Rồi phân tử ấy đi xuống thành sản phẩm, và phosphate rời đi. Với một cái bơm hay một động cơ, phân tử nhận phosphate, hoặc giữ ATP, chính là protein, và cái thay đổi là hình dạng của nó. Tập M12 cho xem những cỗ máy như thế lúc đang làm việc.

::: principle prin:m2-02-shared-molecule (Một phân tử chung trả công, chứ không phải nhiệt) {scope="reactions in water at one temperature, in a cell or a test tube" evidence=ev:m2-02-oxygen-goes-with-phosphate}
Một phản ứng xuống dốc chỉ có thể trả công cho một phản ứng lên dốc khi cả hai có chung một phân tử hoặc một trạng thái của protein. Hai phản ứng chạy cạnh nhau trong cùng một thứ nước thì chia nhau nhiệt, và ở một nhiệt độ thì nhiệt chẳng trả công cho gì cả.
:::

::: check chk:m2-02-shared-in-hexokinase
Hexokinase làm glucose 6-phosphate từ glucose và ATP. Phân tử nào mang năng lượng tự do từ ATP tới sản phẩm? Có chất trung gian như ở glutamine synthetase không?
:::

::: check chk:m2-02-heavy-water
Giả sử thí nghiệm với oxygen nặng được làm bằng *nước* nặng và glutamate thường. Nếu ATP bị nước tách trước, bạn sẽ tìm oxygen nặng ở đâu?
:::

::: check chk:m2-02-share-of-pay
Giả sử glutamine được làm mà không có ATP, và ammonia ở một mol trên lít. Khi phản ứng nằm yên, có bao nhiêu glutamate cho mỗi glutamine? Dùng @eq:m2-02-glutamine-uphill và $RT$ = \qty{2.48}{kJ/mol}.
:::
