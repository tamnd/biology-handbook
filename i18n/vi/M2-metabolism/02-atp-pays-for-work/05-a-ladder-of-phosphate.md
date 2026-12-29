---
title: Một cái thang của phosphate
source: content/M2-metabolism/02-atp-pays-for-work/05-a-ladder-of-phosphate.md
source_hash: "ae11dccd"
translator: agent:m2-ch02
reviewed_by: ""
---

Một vận động viên chạy nước rút khom mình trên bàn đạp xuất phát. Súng nổ, và trong giây tiếp theo các cơ lớn ở chân bắt đầu tách ATP nhanh gấp nhiều lần lúc nghỉ. Máu chưa kịp mang thêm chút oxygen nào. Mà cơ thì có ít ATP tới mức một hai giây là hết. Vậy mà người ấy vẫn chạy.

Có một thứ gì đó làm lại ATP, ngay tại chỗ, nhanh hơn việc thở có thể làm.

## Trao tay một phosphate

::: definition def:m2-02-phosphoryl-transfer (Sự chuyển nhóm phosphoryl) {lean="none: a term of chemistry"}
**Sự chuyển nhóm phosphoryl** là phản ứng trong đó một phosphorus cùng ba oxygen của nó, tức nhóm $\mathrm{-PO_3^{2-}}$, đi từ phân tử này sang phân tử khác. Phân tử cho giữ lại oxygen của cây cầu cũ, còn một nguyên tử của phân tử nhận, thường là một oxygen, tấn công phosphorus.
:::

Hexokinase trao nhóm này từ ATP cho glucose (Tập M1, Chương 10). Khi bên nhận là nước, ta gọi đó là phản ứng thuỷ phân. Nước là một bên nhận giữa nhiều bên nhận.

Nhiều phân tử có thể cho một nhóm như thế. Phân tử nào cho được phân tử nào? Ta cần một cái thước chung, và ta lấy nước. Hãy để mỗi phân tử cho phosphate của nó sang nước, ở điều kiện chuẩn, và ghi lại năng lượng tự do giảm bao nhiêu. Giảm nhiều nghĩa là phân tử ấy giữ phosphate của mình ở trên cao.

| Phân tử cho phosphate của nó sang nước | $\Delta G'^{\circ}$, kJ/mol |
| --- | --- |
| phosphoenolpyruvate | −61,9 |
| 1,3-bisphosphoglycerate | −49,4 |
| phosphocreatine | −43,1 |
| ATP, thành ADP | −30,5 |
| glucose 6-phosphate | −13,8 |

Đây là các giá trị chuẩn ở pH 7 và \qty{25}{°C}, lấy từ bảng trong bài tổng quan của Lucien Bettendorff và Pierre Wins [@bettendorff2026]. @fig:m2-02-phosphate-ladder biến bảng này thành một cái thang. Một phân tử có thể trao phosphate của nó cho một bên nhận ở thấp hơn. ADP, ngồi trên bậc của ATP, có thể nhận từ ba phân tử phía trên. ATP có thể cho glucose ở phía dưới.

::: figure fig:m2-02-phosphate-ladder {fig=m2-02-phosphate-ladder width=1 alt="Một cái thang với một thước từ 0 tới 70 kilôjun trên mol ở bên trái. Năm bậc nằm ở độ cao của chúng, mỗi bậc có một đĩa nhỏ ghi chữ P: phosphoenolpyruvate ở 61,9, 1,3-bisphosphoglycerate ở 49,4, phosphocreatine ở 43,1, ATP ở 30,5 với đồng xu ba chấm của nó, và glucose 6-phosphate ở 13,8. Ba mũi tên đi từ các bậc trên xuống bậc của ATP, và một mũi tên đi từ ATP xuống glucose 6-phosphate."}
Cái thang chuyển phosphate. Độ cao là năng lượng tự do toả ra khi nước lấy phosphate đi, ở điều kiện chuẩn. Một phosphate tự nó có thể được trao xuống dưới, và mỗi mũi tên chỉ một lần trao mà tế bào dùng. Các giá trị lấy từ một bài tổng quan [@bettendorff2026].
:::

Vì sao phosphoenolpyruvate đứng cao đến thế? Vì cái còn lại. Khi phosphate của nó đi mất, phần còn lại là một dạng pyruvate ở hình thế gượng gạo, một enol, và nó rơi ngay về dạng thường gặp. Đó lại là bài học của Mục 2: hãy nhìn vào sản phẩm.

ATP đứng ở *giữa* thang. Chính điều đó làm nó thành đồng xu. Ở trên đỉnh, chẳng gì có thể làm lại nó bằng cách trao một phosphate. Ở dưới đáy, nó chẳng trả công được cho việc gì. Chương 4, Cắt đôi phân tử đường, dùng cả hai bậc trên cùng để làm ra ATP.

::: example ex:m2-02-two-steps-down (Từ phosphocreatine tới ADP)
*Bước 1.* Phosphocreatine và nước cho creatine và phosphate: \qty{-43.1}{kJ/mol}.

*Bước 2.* Đặt phosphate ấy lên ADP là chiều ngược của việc tách ATP: \qty{+30.5}{kJ/mol}.

*Bước 3.* Tổng là $-43.1 + 30.5 = -12.6$ kilôjun trên mol. Nước triệt tiêu. Việc trao đi từ phosphocreatine sang ADP.

*Bước 4. Hằng số.* $K' = e^{12.6/2.479} = 161$, ở pH 7. John Lawson và Richard Veech đo thẳng hằng số này trong ống nghiệm và được 166, ở \qty{38}{°C} với \qty{1}{mmol/L} magnesium tự do [@lawson1979].
:::

## Sáu giây đầu tiên

::: definition def:m2-02-phosphocreatine (Phosphocreatine) {lean="none: the name of a substance"}
**Phosphocreatine** là creatine, một phân tử nhỏ có nitrogen, mang một phosphate trên một nitrogen của nó. Cơ và não giữ nó làm kho phosphate có thể trao cho ADP trong một bước.
:::

Enzyme của bước này là creatine kinase (RHEA:17157) [@bansal2022]:

$$ \text{phosphocreatine} + \text{ADP} + \mathrm{H^+} \rightleftharpoons \text{creatine} + \text{ATP}. $$ {#eq:m2-02-creatine-kinase}

Khi nghỉ, cơ bắp chân có khoảng \qty{35}{mmol/L} phosphocreatine, so với 8 của ATP [@zoladz2010]. Khi ADP tăng, phản ứng chạy sang phải. Nó chỉ cần một bước và không cần oxygen. ATP hầu như không giảm chừng nào còn phosphocreatine. Khi người chạy nghỉ, cũng enzyme ấy chạy ngược, và ATP mới từ ti thể làm đầy lại kho.

::: estimate est:m2-02-six-seconds (Không ai giúp thì ATP đủ dùng bao lâu?)
Tám người đàn ông đạp xe hết sức trong sáu giây. Một mẩu nhỏ của cơ đùi lấy trước và sau cho thấy 57 phần trăm phosphocreatine đã mất. Nó đã làm ra khoảng một nửa lượng ATP không đến từ oxygen, còn việc tách đường thành lactate làm nửa kia [@gaitanos1993].

*Bao nhiêu ATP?* Với 35 milimol phosphocreatine trong một lít, $0.57 \times 35 = 20$ đã được dùng. Nửa kia thêm 20 nữa. Vậy một lít cơ dùng khoảng 40 milimol ATP trong sáu giây, tức gần 7 mỗi giây.

*Lượng sẵn có đủ dùng bao lâu?* Lượng sẵn có vào khoảng 8 milimol trong một lít: $8/7 = 1.1$ giây.

Ta ghép bắp chân của nhóm người này với đùi của nhóm người khác, nên con số thật có thể bằng một nửa hoặc gấp đôi.
:::

@fig:m2-02-sprint cho thấy cái kho trong một cố gắng dài hơn. Sau 30 giây còn lại 17 phần trăm. Sau chưa tới bốn phút nghỉ, nó đã trở lại 79 phần trăm [@bogdanis1996]. Những cuộc chạy dài hơn đợi tới Chương 15, Một cơ thể, nhiều cơ quan.

::: figure fig:m2-02-sprint {fig=m2-02-sprint width=1 alt="Một biểu đồ về lượng phosphocreatine còn lại trong cơ đùi, tính bằng phần trăm của giá trị lúc nghỉ. Bốn cột: 100 lúc nghỉ, 43 sau 6 giây đạp hết sức, 17 sau 30 giây đạp hết sức, và 79 sau 3,8 phút nghỉ tiếp theo. Phía trên là ba hình nhỏ về việc trao: phosphocreatine đưa đĩa phosphate của nó cho một đồng xu ADP hai chấm, và một đồng xu ATP ba chấm cùng creatine tự do đi ra."}
Cái kho trả công trước nhất. Trên: việc trao, với đĩa ghi chữ P là phosphate. Dưới: phosphocreatine trong đùi, tính theo phần của giá trị lúc nghỉ, là trung bình của tám người đàn ông trong mỗi nghiên cứu [@gaitanos1993; @bogdanis1996]. Hai nghiên cứu có những người khác nhau, nên các cột không thuộc về cùng một lần chạy.
:::

## Có phải cơ dùng ATP không?

Suốt ba mươi năm, đây là một chỗ đau. Phosphocreatine được tìm ra năm 1927, và năm 1930 Einar Lundsgaard cho thấy một cơ bị chặn việc tách đường vẫn co và dùng hết phosphocreatine. ATP được biết từ năm 1929. Nhưng khi người ta tìm phần ATP mà một lần co ngắn dùng mất, lượng ATP không hề ít hơn trước [@barclay2023]. Nhiên liệu có phải là ATP không, hay là phosphocreatine?

::: evidence ev:m2-02-atp-is-used (Bắt lấy ATP trước khi nó được làm lại)
*Câu hỏi.* Một cơ đang co tách ATP, hay dùng thẳng phosphocreatine?

*Phương pháp.* Năm 1962, D. F. Cain và R. E. Davies dùng một hoá chất để chặn creatine kinase trong cơ ếch. Hai người cho cơ co, làm đông nó ngay, rồi đo cả hai chất [@cain1962; @barclay2023].

*Đối chứng.* Những cơ không bị chặn. Ở đó phosphocreatine giảm theo công mà cơ đã làm.

*Kết quả.* Khi bị chặn, các cơ vẫn co. Lúc này phosphocreatine không giảm, còn ATP thì giảm.

*Loại trừ.* Ý nghĩ rằng cỗ máy của cơ lấy phosphate từ phosphocreatine. Nếu thế thì cái kho đã vơi và ATP đã giữ nguyên.

*Còn bỏ ngỏ.* Vẫn còn một chút nghi ngờ về những gì khác mà hoá chất ấy làm.
:::

Bấy lâu nay cơ vẫn dùng ATP. Nó được làm lại nhanh tới mức không ai thấy chỗ hụt.

::: check chk:m2-02-ladder-direction
Ở điều kiện chuẩn, glucose 6-phosphate có thể trao phosphate của nó cho ADP không? Hãy tính $\Delta G'^{\circ}$.
:::

::: check chk:m2-02-half-of-store
Một cơ lúc nghỉ có \qty{35}{mmol/L} phosphocreatine và khi chạy nước rút thì tách \qty{7}{mmol/L} ATP mỗi giây. Giả sử chỉ phosphocreatine làm lại ATP. Nó đủ dùng bao lâu?
:::
