---
title: Một nhóm amino đổi chủ
source: content/M2-metabolism/13-nitrogen-in-and-out/02-an-amino-group-changes-hands.md
source_hash: "166476d0"
translator: agent:m2-ch13
reviewed_by: ""
---

Bạn ăn một quả trứng luộc, và phần lớn chất khô trong lòng trắng của nó là protein. Đến ngày mai quả trứng sẽ không còn trong ruột bạn, và các amino acid của nó sẽ ở trong máu. Nhiều amino acid sẽ được xây vào protein mới. Nhưng hôm nay bạn cũng đã phân giải protein của chính mình, và không có cái tủ nào cho những amino acid mà không ai cần. Chất béo có kho, và đường có một cái kho nhỏ. Amino acid thừa thì bị đốt.

Xét cho cùng, mọi nitrogen của thức ăn đều đến từ không khí. Một vài loại vi khuẩn tách được liên kết ba bền chắc của nó và làm ra ammonium cho thực vật hút, và các nhà máy cũng làm được. Tập L1 và M16 kể việc ấy diễn ra thế nào. Không động vật nào làm được. Bạn nhận nitrogen đã làm sẵn, dưới dạng protein, và khoảng 16 phần trăm khối lượng của protein là nitrogen.

Một amino acid là hai thứ trong một. Nó có một khung carbon, có thể đi vào chu trình Krebs hoặc được đổi thành đường. Và nó có một nhóm amino, thứ không làm được như thế. Vậy việc đầu tiên là lấy nhóm amino ra.

## Nhóm ấy di chuyển, và không có gì mất đi

Tế bào không cắt nhóm ấy ra ngay. Nó *trao tay*. Tập F3 đã cho thấy vitamin B6 giữ nhóm ấy trong lúc di chuyển ra sao (@sec:vitamin-b6-and-transamination). Nói ngắn gọn, [[transamination|sự chuyển amin]] lấy nhóm amino từ một amino acid và đặt nó lên một keto acid, và hai chất đổi chỗ cho nhau.

Đây là một ví dụ, với amino acid alanine:

$$ \mathrm{alanine + \text{2-oxoglutarate} \rightleftharpoons pyruvate + glutamate} $$

Hãy đếm các bên tham gia ở mỗi phía: một amino acid và một keto acid. Nitrogen lúc trước nằm trên ba nguyên tử carbon, và bây giờ nằm trên năm. Không có ammonia nào được thả ra và không tốn ATP. Phản ứng ở gần cân bằng, nên nó đi theo chiều mà lượng các chất đẩy nó.

Bây giờ là ý chính. Alanine, aspartate, leucine, tyrosine và phần lớn các amino acid khác, mỗi chất có enzyme riêng. Nhưng gần như mọi enzyme ấy đều dùng *cùng* một chất ở phía bên kia: 2-oxoglutarate, một trong các ngã tư của Chương 1. Vậy dù bạn bắt đầu với amino acid nào, nhóm amino cũng kết thúc trên cùng một phân tử, amino acid glutamate. @fig:m2-13-meeting-point cho thấy những con đường gặp nhau ở đó.

::: figure fig:m2-13-meeting-point {fig=m2-13-meeting-point width=1 alt="Bên trái là bốn thanh dài ngắn khác nhau, alanine, aspartate, leucine và tyrosine, mỗi thanh có một đĩa đặc ghi chữ N. Các mũi tên đôi dẫn tới glutamate ở giữa, một thanh có năm nguyên tử carbon và một đĩa đặc. Sang phải, một mũi tên đôi dẫn tới ammonium, một đĩa đặc đứng một mình, cùng NAD thành NADH. Một mũi tên dẫn về 2-oxoglutarate, một thanh không có đĩa."}
Glutamate là điểm gặp. Nhiều amino acid trao nhóm amino của mình cho 2-oxoglutarate, và chất này trở thành glutamate. Từ đó nitrogen, cái đĩa đặc, có thể được thả ra dưới dạng ammonium, và cái thanh quay về đón nhóm kế tiếp.
:::

Bạn có nhớ phép đếm của Chương 1 không? Glutamate đứng trong 57 phản ứng của người, nhiều hơn mọi phân tử khác có khung carbon riêng. Bây giờ bạn biết vì sao.

## Một enzyme thả nó ra

Ở một chỗ nào đó nitrogen phải rời ra. Enzyme làm việc này là *glutamate dehydrogenase*, nằm trong chất nền của ti thể, và trong gan có rất nhiều enzyme này. Nó lấy hai electron từ glutamate, đưa chúng cho NAD, và để nitrogen đi:

$$ \mathrm{glutamate^{-} + NAD^{+} + H_2O \rightleftharpoons \text{2-oxoglutarate}^{2-} + NH_4^{+} + NADH + H^{+}} $$

Đây là phản ứng RHEA:15133 của cơ sở dữ liệu Rhea [@bansal2022]. Enzyme này cũng dùng được NADP. Trong ống nghiệm, cân bằng nghiêng về phía glutamate. Trong gan các sản phẩm bị lấy đi, và phản ứng có thể đi sang phải. Vậy đây lại là một phản ứng đi theo lượng các chất.

Enzyme này còn có một cái công tắc. ADP làm nó nhanh hơn, và GTP làm nó chậm lại [@nelson2021]. Khi tế bào thiếu ATP thì có nhiều ADP hơn, và nhiều amino acid bị đốt hơn.

::: example ex:m2-13-add-up-alanine (Một phân tử alanine trở thành gì?)
Hãy cộng hai phản ứng và xem còn lại gì.

*Thứ nhất.* alanine + 2-oxoglutarate → pyruvate + glutamate.

*Thứ hai.* glutamate + NAD⁺ + H₂O → 2-oxoglutarate + NH₄⁺ + NADH + H⁺.

*Gạch bỏ những gì đứng ở cả hai phía.* 2-Oxoglutarate đi vào ở phản ứng thứ nhất và đi ra ở phản ứng thứ hai. Glutamate đi ra ở phản ứng thứ nhất và đi vào ở phản ứng thứ hai. Không chất nào bị dùng hết.

*Tổng.*
$$ \mathrm{alanine + NAD^{+} + H_2O \rightarrow pyruvate^{-} + NH_4^{+} + NADH + H^{+}} $$

*Kiểm tra các nguyên tử.* Carbon: 3 ở cả hai phía. Nitrogen, không tính nitrogen của NAD: 1 và 1. Oxygen: $2 + 1 = 3$ ở bên trái và 3 trong pyruvate. Điện tích là $+1$ ở cả hai phía.

*Đọc lại.* Cặp 2-oxoglutarate và glutamate làm việc như một chiếc taxi. Nó chở hết nhóm này đến nhóm khác và sau đó vẫn còn đấy. Vì thế một lượng nhỏ của nó đủ cho nitrogen của cả một bữa ăn. Hãy giữ ý này. Bạn sẽ cần nó ở năm 1932.
:::

::: check chk:m2-13-same-partner
Giả sử mỗi amino acid có một keto acid riêng để trao nhóm, hai mươi chất khác nhau. Hãy nêu hai điều sẽ khó hơn cho tế bào.
:::

::: check chk:m2-13-which-side
Sau bữa ăn gan nhận nhiều ammonium từ ruột, và nó chứa nhiều 2-oxoglutarate cùng NADPH. Khi ấy glutamate dehydrogenase sẽ đi theo chiều nào? Điều đó nói gì về mũi tên đôi?
:::

Các thanh quay về để được chất đầy lần nữa, và pyruvate bị đốt hoặc được đổi thành đường. Còn lại ammonium. Phần lớn các nhóm amino rời ra ở cơ, ruột và não, cách xa nơi làm ra urea. Vậy nitrogen phải đi đường dài. Nó không thể đi dưới dạng ammonia.
