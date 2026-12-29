---
title: Nhiệt, acid và một củ khoai tây sống
source: content/M1-proteins-and-enzymes/10-how-enzymes-speed-up-reactions/06-enzyme-heat-and-acid.md
source_hash: "856dde1c"
translator: agent:m1-ch10
reviewed_by: ""
---

Thạch dứa không đông nếu bạn làm nó bằng dứa tươi. Nó đông tốt với dứa đóng hộp. Quả tươi chứa những enzyme cắt protein của thạch ra từng mảnh. Quả trong hộp đã được đun nóng, và các enzyme của nó không còn cắt được gì.

Vậy đây là một chất xúc tác có điểm yếu. Một cục platinum làm việc ở 500 độ. Một enzyme làm việc được vì một chuỗi dài gấp thành một hình dạng, và nếp gấp được giữ bằng những chỗ tiếp xúc yếu. Cái gì phá nếp gấp thì phá enzyme.

## Hai tác động của nhiệt

Hãy làm ấm một enzyme lên vài độ, và nó làm việc nhanh hơn. Đó là quy tắc của gần như mọi phản ứng: nhiều phân tử hơn có đủ năng lượng để qua rào. Một phản ứng có rào cao được lợi nhiều từ nhiệt, và một phản ứng có rào thấp được lợi ít. Enzyme đã làm cho rào thấp.

::: example ex:m1-10-ten-degrees (Mười độ mua được gì?)
Hãy lấy 25 và \qty{35}{°C}, tức \qty{298}{K} và \qty{308}{K}. Theo phương trình Arrhenius của Tập F2, tốc độ tăng lên với thừa số $e^x$. Số mũ $x$ là rào chia cho $R$, nhân với $1/298 - 1/308 = 1.09 \times 10^{-4}$ cho mỗi kelvin.

*Có enzyme.* Với khoảng một tá enzyme, rào trung bình là khoảng \qty{51}{kJ/mol} [@stockbridge2010]. Chia cho $R$, đó là \qty{6134}{K}. Vậy $x = 6134 \times 1.09 \times 10^{-4} = 0.669$, và thừa số là 1,95. Tốc độ tăng gấp đôi.

*Không có enzyme.* Với cùng những phản ứng ấy trong nước, trung bình là khoảng \qty{117}{kJ/mol}. Bây giờ $x = 14070 \times 1.09 \times 10^{-4} = 1.53$, và thừa số là 4,6. Tốc độ tăng gần năm lần.

*Đọc nó.* Nhiệt thu hẹp một phần khoảng cách giữa hai bên.
:::

Tác động thứ hai của nhiệt là kết liễu enzyme. Trên một nhiệt độ nào đó, các chỗ tiếp xúc yếu cùng nhau buông ra, chuỗi bung ra, và trung tâm hoạt động mất. Đây là sự mất nếp gấp làm lòng trắng trứng đông đặc. Buchner đã thấy nó trong dịch nấm men của ông ở 40 tới \qty{50}{°C} (@sec:enzyme-in-a-crystal).

@fig:m1-10-warm-enzyme ghép hai tác động lại. Tốc độ leo lên chậm, tới một đỉnh, rồi rơi nhanh.

::: figure fig:m1-10-warm-enzyme {fig=m1-10-warm-enzyme width=0.9 alt="Tốc độ của một enzyme theo nhiệt độ từ 0 tới 80 độ C. Một đường cong màu mận leo lên chậm, có đỉnh gần 52 độ rồi rơi dốc xuống gần bằng không ở khoảng 70 độ. Một đường đứt nét tiếp tục leo lên và cho thấy tốc độ của một enzyme còn nguyên vẹn."}
Tốc độ của một enzyme tưởng tượng ở các nhiệt độ khác nhau, một ví dụ với các con số bịa ra. Đường đứt nét cho thấy điều sẽ xảy ra nếu enzyme không mất nếp gấp. Đỉnh không phải là một tính chất cố định của enzyme: nếu bạn chờ lâu hơn trước khi đo, nhiều enzyme hơn đã mất nếp gấp, và đỉnh dời sang trái.
:::

Acid và base đặt proton lên các mạch bên hoặc lấy proton đi, và những điện tích đã giữ chuỗi với nhau mất đi. Trong trung tâm hoạt động cũng vậy, thường một mạch bên phải giữ một proton và một mạch bên khác thì không được giữ. Vậy mỗi enzyme làm việc trong một khoảng pH, thường là pH của nơi nó ở. Pepsin làm việc trong acid của dạ dày bạn. Urease của Sumner mất sức mạnh khi ông cho nó hydrochloric acid.

Có những hư hại sửa lại được. Một protein mất hình dạng trong acid nhẹ có thể gấp trở lại khi acid đã hết, như Chương 6, Trình tự nắm giữ nếp gấp, kể. Quả trứng thì không trở lại, vì những chuỗi đã mất nếp gấp của nó dính vào nhau.

## Thử với một củ khoai tây

Một củ khoai tây là vật sống, và các tế bào của nó làm ra catalase. Enzyme này phân giải hydrogen peroxide: $2\,\mathrm{H_2O_2} \rightarrow 2\,\mathrm{H_2O} + \mathrm{O_2}$. Oxygen làm nên bọt. Ở Tập F2 bạn đã thấy nó sủi bọt. Bây giờ bạn hỏi *bao nhiêu*, và bạn dùng nhiệt để tìm xem cái gì làm việc ấy.

::: lab lab:m1-10-potato-foam (Sống so với luộc) {kind=home kit=kitchen adult=true hazard=2 minutes=60 days=1 replicates=5 people=none control="khoai tây luộc với cùng loại peroxide, và peroxide không có khoai tây"}
*Câu hỏi.* Bọt có đến từ một thứ trong khoai tây mà nhiệt phá huỷ không, và gấp đôi khoai tây sống có cho nhiều bọt hơn không?

*Dự đoán của bạn.* Hãy viết ra chiều cao bọt mà bạn chờ đợi với khoai tây sống, với khoai tây luộc và khi không có khoai tây. Hai thìa khoai tây sống có cho chiều cao gấp đôi một thìa không?

::: safety
Đeo kính bảo hộ hoặc loại kính kín hai bên. Hydrogen peroxide 3 phần trăm mua ở hiệu thuốc làm xót mắt và vết cắt, và tẩy màu vải. Nếu nó vào mắt, hãy rửa dưới vòi nước chảy trong vài phút và nhờ người có chuyên môn y tế giúp. Đừng dùng loại đậm hơn. Hãy làm trong cốc *để hở*: phản ứng sinh khí, và một chai đậy kín có thể nổ. Người lớn rót nước nóng và nấu. Đừng ăn hay uống bất cứ thứ gì của thí nghiệm này, và đừng dùng lại các cốc cho đồ ăn trước khi rửa kĩ.
:::

*Bạn cần.* Một củ khoai tây sống, một cái bào, một cái nồi, một thìa cà phê, và 20 cốc hay li thẳng, trong, cùng cỡ. Một thước kẻ có milimét, một thìa đong, một đồng hồ và một bút đánh dấu. Khoảng 400 mililít hydrogen peroxide 3 phần trăm.

*Các bước.*

1. Bào nửa củ khoai tây ra đĩa. Nấu nửa kia nguyên miếng trong 15 phút, để nguội tới nhiệt độ phòng, rồi cũng bào ra.
2. Đánh dấu các cốc. Năm cốc nhận một thìa cà phê gạt ngang khoai tây sống, năm cốc nhận hai thìa, năm cốc nhận một thìa khoai tây luộc, và năm cốc không có khoai tây. Xếp chúng theo thứ tự trộn lẫn, không theo từng nhóm.
3. Rót \qty{20}{ml} peroxide vào cốc thứ nhất và bấm giờ. Sau hai phút, đọc chiều cao của bọt, từ mặt chất lỏng tới đỉnh bọt, ở thành cốc.
4. Làm tiếp với cốc sau, luôn với cùng một lượng và cùng hai phút.

*Bảng của bạn.* Mỗi cốc một dòng: số thứ tự, trong cốc có gì, chiều cao bọt tính bằng milimét, và bất cứ điều gì lạ. Rồi tính trung bình và khoảng giá trị cho mỗi loại trong bốn loại.

*Từ bảng tới câu trả lời.* Trước hết so thìa khoai sống với thìa khoai luộc. Nếu hai khoảng giá trị không chồng lên nhau, nhiệt đã phá huỷ thứ làm ra bọt. Các cốc không có khoai tây cho bạn biết peroxide tự phân rã nhanh thế nào. Rồi chia trung bình của hai thìa cho trung bình của một thìa.

*Điều gì có thể sai.* Khoai tây luộc ướt hơn và mềm hơn, nên một thìa gạt ngang chứa một lượng khác. Bạn có thể cân các phần nếu có cân nhà bếp. Bọt xẹp xuống trong lúc bạn đọc, nên thời gian phải như nhau cho mọi cốc. Và hai thìa không nhất thiết cho gấp đôi bọt, vì peroxide trong cốc có thể đã hết. Enzyme cho bạn tốc độ; peroxide đặt ra điểm cuối.

*Dọn dẹp.* Để các cốc hở cho tới khi hết sủi bọt. Đổ chất lỏng xuống bồn rửa với nhiều nước. Bỏ khoai tây vào thùng rác hoặc đống ủ, và đừng ăn nó. Rửa cốc và rửa tay.

*Tiếp theo.* Khi một cốc có khoai tây sống đã ngừng sủi, hãy rót thêm peroxide mới. Khi một cốc không có bọt đã đứng mười phút, hãy thêm khoai tây sống. Kết quả nào trong hai kết quả cho bạn biết rằng enzyme chưa bị dùng hết?
:::

@fig:m1-10-potato-cups cho thấy một kết quả có thể xảy ra. Đó không phải là kết quả thật. Hãy dùng kết quả của bạn.

::: figure fig:m1-10-potato-cups {fig=m1-10-potato-cups width=0.95 alt="Bốn cốc trong với cùng một lượng chất lỏng. Chỉ có peroxide: không có bọt. Khoai tây luộc: các mẩu ở đáy và không có bọt. Một thìa khoai tây sống: bọt cao 18 milimét. Hai thìa: bọt cao 27 milimét."}
Bốn cốc sau hai phút, một ví dụ với các con số bịa ra. Hai cốc bên trái là đối chứng. Gấp đôi khoai tây sống cho nhiều bọt hơn, nhưng trong ví dụ này không phải gấp đôi.
:::

Khoai tây luộc vẫn giữ các nguyên tử của catalase. Cái đã mất là nếp gấp. Đây là câu trả lời cho dự đoán cuối cùng của bạn.

::: check chk:m1-10-which-control
Khoai tây luộc của bạn không cho bọt. Một người bạn nói: "Có lẽ peroxide của cậu cũ rồi." Cốc nào của thí nghiệm trả lời người bạn ấy?
:::

::: check chk:m1-10-cold-enzyme
Bạn để một enzyme trong tủ lạnh ở \qty{4}{°C} một ngày, và để một phần khác trong nước nóng ở \qty{80}{°C} một phút. Rồi bạn đo cả hai ở \qty{25}{°C}. Bạn chờ đợi điều gì, và vì sao lạnh và nóng không phải là hai mặt của cùng một thứ?
:::
