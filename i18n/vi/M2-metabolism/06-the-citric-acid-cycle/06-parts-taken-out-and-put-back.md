---
title: Bộ phận lấy ra, bộ phận đưa vào
source: content/M2-metabolism/06-the-citric-acid-cycle/06-parts-taken-out-and-put-back.md
source_hash: "7f2f9222"
translator: agent:m2-ch06
reviewed_by: ""
---

Bị gai hoa hồng đâm vào ngón tay, bạn thấy một giọt đỏ. Màu ấy đến từ haem, một cái vòng phẳng có một nguyên tử sắt ở giữa. Tuỷ xương của bạn lúc nào cũng xây haem cho hồng cầu mới. Phần lớn nguyên tử carbon của nó đến từ succinyl-CoA, tám phân tử cho mỗi haem, lấy thẳng từ cái vòng của chương này [@nelson2021].

Vậy cái vòng không phải là một đường tròn khép kín chỉ để đốt. Nó còn là một kệ để các bộ phận, và @fig:m2-06-exits cho thấy ai lấy gì ở đó.

::: figure fig:m2-06-exits {fig=m2-06-exits width=1 alt="Một cái vòng chạy theo chiều kim đồng hồ, trên đó có bốn tên: oxaloacetate, citrate, 2-oxoglutarate và succinyl-CoA. Các mũi tên đứt nét rời khỏi nó: từ citrate tới acid béo, từ 2-oxoglutarate tới glutamate, từ succinyl-CoA tới haem, từ oxaloacetate tới aspartate và glucose. Một mũi tên đậm có màu đi vào từ pyruvate ở phía trên bên trái tới oxaloacetate, bên cạnh là một đĩa rỗng cho bicarbonate và một đồng xu cho ATP."}
Bốn lối ra khỏi vòng và một lối vào. Mỗi mũi tên đứt nét thay cho một con đường nhiều bước.
:::

*Citrate* rời ti thể khi có nhiều thức ăn, và hai carbon acetyl của nó thành chất béo (Chương 12). *2-Oxoglutarate* nhận một nhóm amino và thành glutamate (Chương 13). *Succinyl-CoA* cho haem. *Oxaloacetate* thành amino acid aspartate, hoặc thành glucose trong gan (Chương 9).

## Cái vòng cạn dần

Giờ hãy đếm carbon. Mỗi nhóm acetyl đưa vào hai, và hai rời đi dưới dạng khí. Bốn carbon của oxaloacetate đi một vòng rồi trở lại. Quay thì cái vòng không được thêm gì. Nếu một phân tử 2-oxoglutarate ra đi để làm glutamate, thì cuối lượt thiếu một oxaloacetate. Nhóm acetyl kế tiếp không tìm được bạn ghép.

Một chỗ rò nhỏ gây hại lớn ở đây, vì ngay từ đầu đã có rất ít oxaloacetate (@ex:m2-06-the-last-step). Thêm acetyl-CoA không giúp được gì. Nó mang vào hai carbon và lấy đi hai. Phải có thứ gì đó mang vào bốn carbon, hoặc ba và một.

## Ba cộng một

Lối vào chính lấy phân tử ba carbon thường gặp nhất và thêm một:

$$ \text{pyruvate} + \text{HCO}_3^- + \text{ATP} \longrightarrow \text{oxaloacetate} + \text{ADP} + \text{P}_\text{i} + \text{H}^+ $$

Enzyme ấy là pyruvate carboxylase, do Merton Utter và Bruce Keech tìm ra năm 1960 [@utter1960]. Kẻ trợ giúp của nó là biotin, một vitamin, gắn vào enzyme bằng một chuỗi dài: thêm một cánh tay đung đưa nữa. ATP trả công cho việc gắn carbon của bicarbonate lên biotin. Cánh tay đung đưa sang, và pyruvate nhận carbon ấy.

::: definition def:m2-06-anaplerotic (Phản ứng bù đắp) {lean="none: a name of a kind of reaction"}
Một **phản ứng bù đắp** (tiếng Anh: anaplerotic reaction) là một phản ứng thêm phân tử từ bên ngoài vào bể của chu trình Krebs, nhờ đó bể vẫn đầy trong khi các bộ phận bị lấy ra. Từ tiếng Anh lấy gốc Hy Lạp và có nghĩa là *làm đầy* [@kornberg1966].
:::

Enzyme này nên làm việc khi nào? Khi có acetyl-CoA không tìm thấy oxaloacetate. Và chính acetyl-CoA là công tắc: không có nó, pyruvate carboxylase của gan hầu như không làm việc [@arnold2023]. Đồng thời acetyl-CoA làm chậm phức hợp pyruvate dehydrogenase của Mục 2. Vậy pyruvate tới ngã rẽ này thì thành acetyl-CoA khi oxaloacetate đang chờ, và thành oxaloacetate khi acetyl-CoA đang chờ.

Còn những lối vào khác. Glutamine và glutamate cho 2-oxoglutarate, và một số amino acid cho propionyl-CoA, chất sau đó thành succinyl-CoA [@arnold2023].

::: example ex:m2-06-glutamate-from-sugar (Làm một glutamate từ đường)
Một tế bào có glucose và ammonium và cần khung carbon của glutamate, tức là 2-oxoglutarate, năm carbon.

*Pyruvate thứ nhất.* Pyruvate carboxylase: $3 + 1 = 4$ carbon, oxaloacetate.

*Pyruvate thứ hai.* Pyruvate dehydrogenase: $3 - 1 = 2$ carbon, một nhóm acetyl.

*Nối lại, rồi đi tới bước 3.* $4 + 2 = 6$ carbon trong citrate, và một carbon rời đi thành carbon dioxide. Còn lại năm.

*Sổ sách.* Vào: $3 + 3 + 1 = 7$. Ra: $5 + 1 + 1 = 7$.

*Ý nghĩa.* Một glucose cho khung carbon của một glutamate, và cái vòng không mất gì.
:::

Điều này cũng giải thích vì sao acetate đánh dấu vào được glucose của những người tình nguyện ở Mục 4. Dấu nằm trong oxaloacetate, và một phần oxaloacetate rời vòng để làm glucose. Một dấu có thể đi con đường này dù một nhóm acetyl không thêm gì cho nó (Chương 11).

## Không oxygen, không vòng

Không bước nào của vòng dùng khí oxygen. Vậy vì sao cái vòng dừng khi tế bào không có oxygen?

*Hãy xem nó cần ai.* Một lượt cần ba NAD⁺ và một FAD, và nó trả lại ba NADH và một FADH₂.

*Tế bào có ít NAD.* Cũng những phân tử ấy phải được làm rỗng rồi dùng lại, nhiều lần mỗi phút. Trong ti thể, chuỗi hô hấp làm rỗng chúng và trao electron cho oxygen (Chương 7).

*Không có oxygen thì chuỗi bị đầy.* Không ai nhận electron. NADH dồn lại, và NAD⁺ cạn đi.

*Cái vòng chịu ảnh hưởng ngay.* Bước 3, 4 và 8 không còn NAD⁺ để làm việc. NADH cũng làm chậm citrate synthase, isocitrate dehydrogenase và phức hợp 2-oxoglutarate dehydrogenase. Phức hợp pyruvate dehydrogenase cũng cần NAD⁺, nên cánh cửa đóng lại.

Vậy cái vòng không dùng oxygen mà vẫn phụ thuộc vào oxygen, như cối xay nước phụ thuộc vào dòng thoát phía dưới. Đó là câu trả lời cho dự đoán thứ ba của bạn. Đường phân có thể đi tiếp, vì nó có một cách khác để làm rỗng NADH của mình, và đó là Chương 5.

Một số vi khuẩn sống không có oxygen mà vẫn cần các bộ phận. Chúng giữ lại những mảnh của vòng và chạy chúng như hai nhánh hở đi từ oxaloacetate, một nhánh chạy ngược [@nelson2021].

::: check chk:m2-06-more-acetyl
Một cái vòng đã mất một nửa oxaloacetate qua một lối ra. Có người đề nghị thêm acetyl-CoA. Vì sao việc ấy không làm đầy lại cái vòng?
:::

::: check chk:m2-06-biotin-lost
Lòng trắng trứng sống có một protein giữ biotin chặt tới mức không gì khác dùng được nó. Trong một ống nghiệm có protein này, phản ứng nào của mục này sẽ đứng yên, và trong một tế bào gan đang làm glucose, lối nào trong bốn lối ra sẽ gặp khó trước tiên?
:::

Bạn đã nhìn cái vòng từ bên trong. Bây giờ hãy lùi lại, từ cánh tay trong một protein tới tất cả con người trên Trái Đất.
