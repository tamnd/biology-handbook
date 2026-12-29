---
title: Một đời sống trên một dòng
source: content/L1-ecology/05-life-histories/01-a-life-on-one-line.md
source_hash: "f4b1119f"
translator: agent:l1-ch05
reviewed_by: ""
---

Hãy trở lại với cây cỏ ở chân tường. Đầu mùa xuân nó là một vòng lá nằm sát đất, không rộng hơn một đồng xu. Rồi một thân mảnh vươn lên, mang hoa và những quả dài. Vài tuần sau quả nứt ra, và cây chết. Hạt của nó nằm trong đất, có hạt nằm nhiều năm [@kramer2015].

Bạn có thể viết cuộc đời này trên một dòng: một hạt, một quãng lớn lên, một lần ra hoa, một kết thúc. Bạn có thể làm như vậy với một con cá voi hay một con người, rồi đặt các dòng cạnh nhau như ở @fig:l1-05-life-lines.

::: figure fig:l1-05-life-lines {fig=l1-05-life-lines width=1 alt="Bảy thanh trên một trục thời gian từ một tuần đến ba trăm năm, với bước bằng nhau cho tỉ số bằng nhau. Mỗi thanh nhạt màu đến tuổi con cái có thể sinh sản, và sẫm màu từ đó đến tuổi kỉ lục. Cải Arabidopsis, khoảng bảy tuần, và trúc đen, 120 năm, kết thúc bằng một chấm màu: chúng sinh sản một lần rồi chết. Chuột nhà: 42 ngày và 4 năm. Dơi nâu nhỏ: 210 ngày và 34 năm. Bạc má lớn: 1 và 15 năm. Người: 13 và 122 năm. Cá voi đầu cong: 22 và 211 năm."}
Bảy đời sống trên một trục. Bước bằng nhau nghĩa là tỉ số bằng nhau, nên bước từ 1 đến 10 năm dài bằng bước từ 10 đến 100 năm. Phần sẫm kết thúc ở đời sống dài nhất từng được ghi lại, và phần lớn con vật chết từ lâu trước đó. Động vật: con cái trong cơ sở dữ liệu AnAge [@demagalhaes2024]. Cải Arabidopsis: các dòng nhanh [@kramer2015]. Tre trúc: một dạng của trúc đen [@yamada2023].
:::

Chuột nhà có thể sinh sản khi được 42 ngày, dơi nâu nhỏ khi được 210 ngày và cá voi đầu cong khi được 22 năm. Đến lúc ấy, mọi con chuột sinh cùng ngày với con cá voi đã chết từ nhiều năm. Cây trúc lớn trong 120 năm, ra hoa một lần rồi chết.

::: definition def:l1-05-life-history (Lịch sử đời sống) {lean="none: a definition of life science with no formal content"}
**Lịch sử đời sống** của một sinh vật là thời gian biểu của cuộc đời nó, viết bằng số. Nó cho biết sinh vật lớn nhanh đến đâu, sinh sản lần đầu ở tuổi nào và cỡ nào, và sinh sản bao nhiêu lần. Nó cũng cho biết sinh vật có bao nhiêu con, con lớn cỡ nào, và nguy cơ chết thay đổi theo tuổi ra sao. Với một loài hay một quần thể, đó là trung bình của những con số này trên nhiều cá thể.
:::

*Tuổi trưởng thành* là tuổi mà một cá thể có thể sinh sản lần đầu. Bạn sẽ gặp nó ở mỗi phần.

## Đếm con gái

Trung bình một quả trứng để lại bao nhiêu con gái? Nếu câu trả lời là một, mỗi con cái thay thế đúng bản thân nó, và số lượng giữ gần như không đổi. Nếu nhỏ hơn một, quần thể co lại.

Bạn có thể đếm điều này bằng tay. Đây là một ví dụ với số bịa ra cho một loài chim nhỏ. Ta theo dõi 1 000 quả trứng chứa con cái, và chỉ đếm những quả trứng của thế hệ sau cũng chứa con cái. Chim sinh sản lần đầu khi được một tuổi.

| Tuổi (năm) | Còn sống | Trứng con gái của mỗi con | Tổng số trứng con gái |
| --- | --- | --- | --- |
| 0 | 1 000 | 0 | 0 |
| 1 | 200 | 2 | 400 |
| 2 | 100 | 3 | 300 |
| 3 | 50 | 4 | 200 |
| 4 | 25 | 4 | 100 |
| 5 | 0 | 0 | 0 |

Mỗi số ở cột cuối là tích của hai số đứng trước nó. Tổng của cột là 1 000. Vậy 1 000 quả trứng để lại 1 000 quả trứng con gái, tức là một cho mỗi quả. Một bảng như thế là một [[life-table>|bảng sống]], và tổng tính cho mỗi quả trứng là [[net-reproductive-rate>|tỉ suất sinh sản thực]]. Tập L2 xây tiếp trên cả hai. Ở đây bạn chỉ cần cách đếm.

Một con chim ba tuổi đẻ nhiều gấp đôi một con chim một tuổi. Thế nhưng tính tổng thì chim một tuổi cho nhiều trứng gấp đôi, vì số chim ấy đông gấp bốn.

::: example ex:l1-05-wait-a-year (Đợi thì mất gì?)
Giả sử chim trong bảng không sinh sản ở năm đầu tiên, và không có gì khác thay đổi. 400 quả trứng con gái của năm đầu mất đi. Tổng là $300 + 200 + 100 = 600$, tức $600/1000 = 0.6$ cho mỗi quả trứng.

Một quần thể có 0,6 con gái cho mỗi quả trứng co lại còn hơn một phần ba một chút sau hai thế hệ, vì $0.6 \times 0.6 = 0.36$. Vậy một con chim chỉ có thể đợi nếu việc đợi đem lại một thứ gì đó: nhiều trứng hơn về sau, con lớn hơn, hoặc cơ hội sống tốt hơn. Các phần sau đi tìm những cái lợi như thế.
:::

## Thời gian cũng được tính

Sinh con sớm còn có một lợi thế thứ hai, và nó không hiện ra trong phép cộng. Hãy lấy hai loại côn trùng bịa ra. Ở cả hai, mỗi con cái để lại hai con gái rồi chết. Loại thứ nhất làm việc đó khi được một tuổi, loại thứ hai khi được hai tuổi. Cả hai đều để lại hai con gái cho mỗi quả trứng. Hãy bắt đầu mỗi loại với một con cái.

| Năm | Trưởng thành lúc 1 tuổi | Trưởng thành lúc 2 tuổi |
| --- | --- | --- |
| 0 | 1 | 1 |
| 1 | 2 | 1 |
| 2 | 4 | 2 |
| 3 | 8 | 2 |
| 4 | 16 | 4 |

Sau bốn năm, loại sớm có số con cái gấp bốn lần. Nó đã qua bốn thế hệ trong thời gian loại kia qua hai. Tác dụng này phụ thuộc vào sự tăng số lượng. Trong một quần thể giữ nguyên số lượng, mỗi con cái để lại một con gái, và một nhân một vẫn là một, dù các thế hệ nối nhau nhanh đến đâu. Vì vậy sinh sản sớm có lợi nhất ở nơi số lượng đang tăng.

Cả hai bảng đều nói sinh sản sớm được gì, và không gì trong đó nói nó mất gì. Nếu không mất gì, một sinh vật sinh sản ngay khi ra đời, có vô số con và không bao giờ chết sẽ để lại nhiều con cháu nhất. Phần còn lại của chương hỏi điều gì cản đường.

::: check chk:l1-05-daughters-by-hand
Trong bảng của loài chim nhỏ, giả sử một kẻ săn mồi mới trên đảo chỉ bắt chim quá hai tuổi, nên không con chim nào sống đến ba tuổi. Bây giờ một quả trứng để lại bao nhiêu trứng con gái? Những hàng nào đã thay đổi?
:::
