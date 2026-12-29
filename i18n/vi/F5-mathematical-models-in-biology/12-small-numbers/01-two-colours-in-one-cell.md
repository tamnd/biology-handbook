---
title: Hai màu trong một tế bào
source: content/F5-mathematical-models-in-biology/12-small-numbers/01-two-colours-in-one-cell.md
source_hash: "6742ee31"
translator: agent:f5-ch12
reviewed_by: ""
---

Năm 2002, Michael Elowitz, Arnold Levine, Eric Siggia và Peter Swain hỏi vì sao các tế bào chị em có cùng DNA lại không giống nhau [@elowitz2002]. Họ làm việc với *Escherichia coli* và đưa hai gene vào DNA của nó. Một gene mã hoá một protein phát sáng xanh lơ, gene kia mã hoá một protein phát sáng vàng.

## Cùng một công tắc, hai lần

Phía trước một gene có một đoạn DNA là nơi tế bào bắt đầu đọc. Đoạn này gọi là promoter, và nó hoạt động như công tắc của gene. Khi gene được đọc, tế bào tạo ra một RNA thông tin, là một sợi mảnh mang lời nhắn. Ribosome đọc RNA thông tin và tạo protein từ đó. Sau vài phút, RNA thông tin bị phá huỷ. Tất cả những việc này là [[gene-expression>|biểu hiện gene]].

Hai gene của thí nghiệm có promoter giống hệt nhau. Chúng cũng nằm cách đều điểm mà việc sao chép DNA bắt đầu, nên một tế bào chứa số bản sao của gene này bằng số bản sao của gene kia [@elowitz2002].

Bây giờ hãy so sánh hai cách giải thích vì sao các tế bào chị em không bằng nhau.

- *Có gì đó của cả tế bào khác nhau.* Một tế bào lớn hơn, hoặc có nhiều ribosome hơn. Điều này làm cả hai màu thay đổi theo cùng một hướng.
- *Các bước ở mỗi gene là chuyện may rủi.* RNA thông tin tiếp theo lúc này đến từ gene này, lúc khác đến từ gene kia. Điều này làm mỗi màu thay đổi riêng.

Một màu không phân biệt được hai cách giải thích. Hai màu thì được.

## Đọc hình

Ở ô a của @fig:f5-12-two-colours, các chấm nằm dọc theo đường mà hai màu bằng nhau. Các tế bào khác nhau, nhưng trong mỗi tế bào hai gene khớp nhau. Ở ô b, các chấm lấp đầy một đám mây tròn, và biết một màu của tế bào không giúp bạn đoán màu kia. Ở ô c, cả hai nguyên nhân cùng tác động.

::: figure fig:f5-12-two-colours {fig=f5-12-two-colours width=1 alt="Ba đồ thị của ánh sáng vàng theo ánh sáng xanh lơ, cả hai từ 0 đến 2 lần trung bình, với một đường mảnh chỉ nơi hai ánh sáng bằng nhau. Ô a, cả tế bào khác nhau: các chấm nằm sát đường ấy. Ô b, mỗi gene may rủi riêng: một đám mây tròn quanh điểm 1, 1. Ô c, cả hai: một đám mây dài dọc theo đường, có một chút bề ngang."}
Hai màu tách hai nguyên nhân. Mỗi chấm là một tế bào của một mô phỏng với các con số được đặt ra. (a) Chỉ có cả tế bào khác nhau. (b) Mỗi gene may rủi riêng. (c) Cả hai. Bề ngang của đám mây cho thấy may rủi của từng gene.
:::

## Các tế bào cho thấy điều gì

Các tác giả ghi độ tản của ánh sáng bằng độ lệch chuẩn chia cho trung bình. Đó là hệ số biến thiên của Tập F4, và trong lĩnh vực này người ta gọi nó là *độ nhiễu*. Nếu một tế bào điển hình lệch khỏi trung bình 20 phần trăm thì độ nhiễu là 0,20.

::: evidence ev:f5-12-two-colours (Hai gene có cùng công tắc có khớp nhau trong một tế bào không?)
*Câu hỏi.* Các tế bào có cùng DNA khác nhau vì cả tế bào khác nhau, hay vì các bước ở mỗi gene là chuyện may rủi?

*Phương pháp.* Các chủng *E. coli* mang một gene cho ánh sáng xanh lơ và một gene cho ánh sáng vàng, với promoter giống hệt nhau. Độ tản của ánh sáng được tách thành phần mà hai gene có chung và phần mà mỗi gene có riêng [@elowitz2002].

*Đối chứng.* Hai gene là đối chứng của nhau, vì chúng nằm trong cùng một tế bào ở cùng một lúc. Ở một số chủng, một protein ức chế giữ cho các promoter gần như đóng. Sau đó, một chất gỡ protein ức chế khỏi DNA được đưa vào chính chủng ấy.

*Kết quả.* Phần riêng không bao giờ bằng không. Nó là 0,055 khi các promoter mở và từ 0,19 đến 0,25 khi protein ức chế hoạt động, như bảng dưới đây cho thấy.

*Loại trừ.* Nó loại trừ việc các tế bào chị em chỉ khác nhau vì trạng thái của cả tế bào. Nếu vậy, hai màu của một tế bào sẽ bằng nhau, chỉ lệch trong sai số của phép đo.

*Còn bỏ ngỏ.* Các con số không cho biết bước nào mang đến may rủi, bước tạo RNA thông tin hay bước tạo protein.
:::

| Chủng | Trạng thái của các gene | Protein, so với M22 | Phần riêng | Phần chung | Tổng |
| --- | --- | --- | --- | --- | --- |
| M22 | mở, không có protein ức chế | 1 | 0,055 | 0,054 | 0,077 |
| MG22 | bị giữ gần như đóng | 0,057 | 0,19 | 0,32 | 0,37 |
| RP22 | bị giữ gần như đóng | 0,030 | 0,25 | 0,33 | 0,41 |
| RP22 | đã gỡ protein ức chế | 1,00 | 0,063 | 0,098 | 0,117 |

Từ hàng thứ nhất sang hàng thứ hai, các tế bào tạo ít protein hơn, và độ tản tăng khoảng năm lần. Con số nhỏ là con số nhiễu, và để biết lí do, ta cần một mô hình.

## Các phần cộng theo bình phương

Ở hàng thứ hai, cộng thẳng hai phần sẽ được 0,51, còn bảng ghi 0,37. Với hai nguyên nhân độc lập của độ tản, phải cộng các bình phương.

::: example ex:f5-12-squares (Tổng độ nhiễu của chủng MG22)
Phần riêng là 0,19 và phần chung là 0,32. Tổng là $\sqrt{0.19^2 + 0.32^2} = \sqrt{0.0361 + 0.1024} = 0.37$, đúng con số trong bảng. Tính theo bình phương, phần riêng chiếm $0.0361/0.1385 = 0.26$ của tổng, tức khoảng một phần tư.
:::

Lí do là [[variance>|phương sai]] của tổng hai đại lượng độc lập bằng tổng các phương sai của chúng, và phương sai là bình phương của độ lệch chuẩn. Tập P1 của Math 3.0 có phần chứng minh. Việc hai nguyên nhân độc lập với nhau là một giả định.

::: check chk:f5-12-one-colour
Một người bạn làm lại thí nghiệm chỉ với gene xanh lơ, và thấy độ nhiễu là 0,37. Người bạn ấy không thể biết được điều gì?
:::

::: check chk:f5-12-equal-cells
Ở một chủng, các tế bào khác nhau nhiều, nhưng mỗi tế bào có ánh sáng hai màu bằng nhau. Các chấm của chủng này sẽ nằm ở đâu trong @fig:f5-12-two-colours? Phần nào của độ nhiễu gần bằng không?
:::
