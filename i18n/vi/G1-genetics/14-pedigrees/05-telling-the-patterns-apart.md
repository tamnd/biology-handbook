---
title: Phân biệt các khuôn mẫu
source: content/G1-genetics/14-pedigrees/05-telling-the-patterns-apart.md
source_hash: 3828cd77
translator: agent:g1-c1-14
reviewed_by: ""
---

Giờ bạn có bốn khuôn mẫu, và một phả hệ mới đến mà không nhãn trên nó. Nhiệm vụ là đọc ra phương thức di truyền nhiều khả năng nhất. @fig:g1-14-four-patterns đặt bốn khuôn mẫu đơn gene cạnh nhau, mỗi khuôn mẫu một phả hệ ngắn, để bạn có thể giữ chúng trong tầm mắt cùng lúc và so sánh các dấu hiệu của chúng.

::: figure fig:g1-14-four-patterns {fig=g1-14-four-patterns width=1 alt="Bốn phả hệ ngắn trong một lưới hai nhân hai, mỗi phả hệ cho một khuôn mẫu đơn gene, mỗi phả hệ qua hai thế hệ ghi I và II. Hình vuông là nam, vòng tròn là nữ; một ký hiệu tô đậm là mắc bệnh và một ký hiệu có chấm là một thể mang. Bảng (a), trội trên nhiễm sắc thể thường: một người bố mắc bệnh và một người mẹ không mắc bệnh, với ba con trong đó hai mắc bệnh, tính trạng ở cả hai thế hệ và ở cả hai giới. Bảng (b), lặn trên nhiễm sắc thể thường: hai bố mẹ không mắc bệnh với ba con trong đó một, một con trai, mắc bệnh, nên tính trạng bỏ cách từ bố mẹ. Bảng (c), lặn liên kết X: một người mẹ thể mang và một người bố không mắc bệnh, với một con trai mắc bệnh, một con gái thể mang và một con trai không mắc bệnh. Bảng (d), trội liên kết X: một người bố mắc bệnh và một người mẹ không mắc bệnh, với hai con gái đều mắc bệnh và một con trai không mắc bệnh, nên mọi con gái của người bố mắc bệnh đều mắc bệnh và không con trai nào mắc."}
Bốn khuôn mẫu đơn gene chung lại. Trội trên nhiễm sắc thể thường: tính trạng ở mọi thế hệ, ở cả hai giới, mọi đứa con mắc bệnh đều có một người bố mẹ mắc bệnh. Lặn trên nhiễm sắc thể thường: tính trạng bỏ cách, sinh ra cho bố mẹ không mắc bệnh, ở cả hai giới. Lặn liên kết X: chủ yếu con đực, qua các người mẹ thể mang, không có bố sang con trai. Trội liên kết X: cả hai giới, nhưng một người bố mắc bệnh cho nó cho mọi con gái và cho không con trai nào.
:::

Hãy đọc một phả hệ bằng một danh sách câu hỏi ngắn, theo thứ tự. Các câu hỏi phân loại bốn khuôn mẫu bằng hai nhát cắt: trước hết trội đối lặn, rồi nhiễm sắc thể thường đối liên kết X.

::: principle prin:g1-14-read-a-pedigree (Cách đọc phương thức di truyền nhiều khả năng nhất từ một phả hệ) {scope="a single-gene trait in a pedigree of a few generations"}
Hãy hỏi về một phả hệ, lần lượt:

1. Có phải mọi người mắc bệnh đều có một người bố mẹ mắc bệnh, nên tính trạng xuất hiện ở mọi thế hệ không? Nếu có, hãy nghi một allele trội. Nếu tính trạng bỏ cách đời và những đứa con mắc bệnh được sinh ra cho bố mẹ không mắc bệnh, hãy nghi một allele lặn.
2. Có một cuộc hôn phối của một người bố mắc bệnh với một người mẹ không mắc bệnh không? Nếu các con trai của ông có thể mắc bệnh, gene nằm trên nhiễm sắc thể thường, không nằm trên X. Nếu mọi con gái đều mắc bệnh và không con trai nào mắc, gene là trội liên kết X.
3. Tính trạng có rơi vào con đực nhiều hơn hẳn, truyền từ những người đàn ông mắc bệnh qua những con gái không mắc bệnh đến các cháu trai không? Đó là dấu của một allele lặn liên kết X. Một tính trạng rơi vào cả hai giới gần như ngang nhau thì nhiều khả năng nằm trên nhiễm sắc thể thường.
4. Bố mẹ của một đứa con mắc bệnh có phải là người thân không, cho thấy bằng một đường kép? Điều đó thiên về một allele lặn hiếm trên nhiễm sắc thể thường.

Không một gia đình đơn lẻ nào giải quyết được câu trả lời, vì một gia đình nhỏ có thể gây hiểu lầm do ngẫu nhiên. Bạn đưa ra khuôn mẫu nhiều khả năng nhất, và nói phép lai nào sẽ kiểm tra nó.
:::

Sự thật làm việc nhiều nhất là sự truyền từ bố sang con trai. Một con trai không bao giờ lấy nhiễm sắc thể X của bố mình, nên nếu một tính trạng truyền từ một người bố mắc bệnh sang một con trai mắc bệnh, gene không thể nằm trên X. Điều đó loại trừ cả hai khuôn mẫu liên kết X trong một nhát và để lại hai khuôn mẫu trên nhiễm sắc thể thường, để được phân loại theo việc tính trạng có bỏ cách đời hay không. Sự thật hữu ích kế tiếp là người bố mắc bệnh mà các con gái đều mắc bệnh và các con trai đều sạch, điều này ghim tính trạng là trội liên kết X chứ không gì khác.

::: example ex:g1-14-unknown-pedigree (Đọc một phả hệ không nhãn)
Giả sử một phả hệ cho thấy một tính trạng ở số lượng đàn ông và phụ nữ gần ngang nhau, có mặt ở mỗi thế hệ trong ba thế hệ, và ở một chỗ một người bố mắc bệnh có một con trai mắc bệnh. Hãy làm theo các câu hỏi. Tính trạng xuất hiện ở mọi thế hệ, nên hãy nghi một allele trội. Có sự truyền từ bố sang con trai, nên gene nằm trên một nhiễm sắc thể thường, không nằm trên X. Cả hai giới đều mắc bệnh gần ngang nhau, điều này hợp với một nhiễm sắc thể thường. Cách đọc là trội trên nhiễm sắc thể thường. Để kiểm tra, hãy xác nhận rằng khoảng một nửa số con của mỗi người bố mẹ mắc bệnh là mắc bệnh, và rằng không người không mắc bệnh nào có con mắc bệnh.
:::

Hai khuôn mẫu nữa lại trông khác, và bạn nên biết chúng để không nhầm chúng với bốn khuôn mẫu trên. Cả hai đến từ bên ngoài các nhiễm sắc thể thường và nhiễm sắc thể X. Một gene trên nhiễm sắc thể Y chỉ được mang bởi con đực và truyền từ một người bố cho mỗi một trong các con trai của ông và cho không con gái nào. Một tính trạng chạy nghiêm ngặt xuống dòng đực, bố sang con trai sang cháu trai, không người phụ nữ nào từng mắc bệnh hay mang nó, là liên kết Y. Khuôn mẫu thứ hai đến từ ty thể, nhà máy điện của tế bào, vốn mang một ít DNA của riêng chúng và được thừa hưởng gần như chỉ qua trứng. Một tính trạng từ một lỗi trong DNA ấy truyền từ một người mẹ mắc bệnh cho tất cả con của bà, con trai và con gái như nhau, nhưng một người bố mắc bệnh truyền nó cho không ai cả, vì tinh trùng của ông cho gần như không ty thể nào cho thế hệ sau. Không khuôn mẫu nào là di truyền đơn gene trên một nhiễm sắc thể trong nhân, và cả hai được theo tiếp trong Tập G4.

Với đại đa số các phả hệ bạn sẽ gặp, bốn khuôn mẫu đơn gene là đủ, và các câu hỏi trên sẽ đưa bạn đến khuôn mẫu nhiều khả năng nhất. Bước cuối là biến một cách đọc thành một con số: cho trước khuôn mẫu, cơ hội mà một người cụ thể mang allele hoặc đứa con kế tiếp mắc bệnh là bao nhiêu. @sec:a-risk-from-a-pedigree làm điều này.

::: check chk:g1-14-first-question
Khi bạn đọc một phả hệ không nhãn, quan sát đơn lẻ nào cho bạn biết nhanh nhất rằng một gene không nằm trên nhiễm sắc thể X? Hãy giải thích vì sao nó loại trừ cả hai khuôn mẫu liên kết X.
:::

::: check chk:g1-14-sex-ratio
Hai phả hệ cho thấy một tính trạng lặn. Ở một phả hệ nó rơi vào cả hai giới gần ngang nhau; ở phả hệ kia nó rơi gần như chỉ vào con đực. Mỗi tỷ lệ giới gợi ý điều gì về nơi gene nằm?
:::

::: check chk:g1-14-y-and-mito
Hãy mô tả một tính trạng liên kết Y và một tính trạng ty thể mỗi loại truyền qua một gia đình ra sao. Mỗi loại khác với bốn khuôn mẫu đơn gene trên các nhiễm sắc thể thường và nhiễm sắc thể X như thế nào?
:::
