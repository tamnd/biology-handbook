---
title: Một bộ mã khác trong ti thể của bạn
source: content/G2-molecular-biology/07-the-genetic-code/07-exceptions-in-mitochondria.md
source_hash: "fc981370"
translator: agent:g2-ch07
reviewed_by: ""
---

Hãy lấy một gene người từ ti thể. Nó đánh vần ra một phần của enzyme trao electron cho oxygen, và tên nó là MT-CO2. Đưa 684 chữ của nó vào một chương trình máy tính biết bánh xe của @sec:the-rest-of-the-sixty-four. Chương trình viết ra 64 amino acid, gặp UGA, rồi dừng. Protein thật có 227.

Chương trình bị hỏng chăng? Không. Nó đã dùng sai bảng.

## Quả tim bò nói gì

[[mitochondrion|Ti thể]] của bạn có một DNA nhỏ của riêng nó (Tập C1), và ribosome của riêng nó. Năm 1979 Bart Barrell, Alan Bankier và Jacques Drouin đã đọc gene này từ ti thể người. Các amino acid của cùng protein ấy đã được biết ở tim bò, nơi dễ lấy được lượng lớn [@barrell1979]. Họ đặt hai thứ cạnh nhau.

Hai bên giống nhau ở hầu hết các chỗ, đúng như bạn chờ đợi ở hai loài thú. Nhưng ở giữa gene người có UGA. Trong protein của bò, chỗ tương ứng có tryptophan, và chuỗi vẫn đi tiếp.

::: evidence ev:g2-07-human-mitochondria (UGA có nghĩa khác trong ti thể người không?)
*Câu hỏi.* Trong ti thể người, UGA có kết thúc chuỗi như ở nơi khác không?

*Phương pháp.* Thứ tự base trong gene người được đặt cạnh thứ tự amino acid trong protein của bò, từng codon một [@barrell1979].

*Đối chứng.* Phần còn lại của gene là đối chứng. Nếu trình tự DNA có một chỗ đọc nhầm làm lệch khung, hai hàng sẽ khác nhau từ chỗ ấy trở đi. Chúng vẫn đi đúng nhịp với nhau.

*Kết quả.* Ở chỗ gene người có UGA, protein của bò có tryptophan. Cũng theo cách ấy, AUA có vẻ đứng cho methionine chứ không phải isoleucine.

*Loại trừ.* Rằng mã giống nhau ở mọi nơi có protein được làm ra.

*Còn bỏ ngỏ.* Protein thì của bò và gene thì của người. Các công trình về sau trên nhiều loài mới cho bảng đang dùng bây giờ.
:::

Ngày nay bạn có thể làm lại việc đó. Trong bản ghi của DNA ti thể người, MT-CO2 có UGA ở các codon 65, 106 và 163 [@enahumanmito]. Nó có tám codon AUA. Đọc bằng bánh xe thì nó vỡ ra từng mẩu. Đọc bằng bảng kia thì nó cho một chuỗi 227 amino acid, rồi đến UAG, từ dừng trong cả hai bộ mã.

## Danh sách đã công bố

Các biến thể của mã được gom trong một danh sách, mỗi biến thể có một số. Andrzej Elzanowski và Jim Ostell giữ danh sách ấy. Sách này dùng phiên bản `4.5` [@ncbicodes2026], trong bản sao đi kèm Biopython, một bộ chương trình miễn phí cho người làm sinh học [@cock2009]. Số 1 là mã chuẩn. Đây là năm bộ mã khác và những từ mà ở đó chúng khác mã chuẩn.

| Số và tên trong danh sách | UGA | AUA | AGA và AGG | Các từ khác |
| --- | --- | --- | --- | --- |
| 1, chuẩn | dừng | Ile | Arg | (bánh xe) |
| 2, ti thể của động vật có xương sống | Trp | Met | dừng | không |
| 3, ti thể của nấm men | Trp | Met | Arg | CUU, CUC, CUA và CUG là Thr |
| 4, ti thể của nấm mốc, và *Mycoplasma* | Trp | Ile | Arg | không |
| 5, ti thể của động vật không xương sống | Trp | Met | Ser | không |
| 6, nhân của trùng lông | dừng | Ile | Arg | UAA và UAG là Gln |

Hàng 4 và hàng 6 cho thấy không chỉ ti thể mới có bộ mã khác. Ở *Mycoplasma*, những vi khuẩn không có vách, UGA là tryptophan [@yamao1985]. Ở trùng lông, những tế bào đơn có các hàng lông mảnh, hai trong các từ dừng gọi glutamine, và chuyện này xảy ra trong nhân. Người ta tìm thấy nó ở *Tetrahymena*, một loài trùng lông sống trong ao [@horowitz1985]. Một cuộc tìm kiếm trong hơn 250 000 hệ gene của vi khuẩn và vi khuẩn cổ tìm ra năm thay đổi mới, và các tác giả đếm được hơn 30 nhánh của sự sống mà ở đó mã đã đổi [@shulgina2021].

Các thay đổi thì nhỏ: khoảng sáu mươi từ giống nhau trong mọi bảng. Một bộ mã bắt đầu lại từ đầu sẽ trông như một lần xáo bài khác. Còn đây là những bản sao của một bảng cũ, với vài thay đổi nhỏ. Chương 15, Phân tử và tiến hoá, hỏi vì sao bảng khó thay đổi đến thế, và làm sao nó có thể thay đổi được.

::: compare cmp:g2-07-two-codes-in-a-cell (Hai bộ mã trong một tế bào người)
| | Thông điệp từ nhân | Thông điệp làm trong ti thể |
| --- | --- | --- |
| Chúng được dịch ở đâu? | trên ribosome trong bào tương | trên ribosome bên trong ti thể |
| Bao nhiêu từ gọi một amino acid? | 61 | 60 |
| Những từ nào là từ dừng? | UAA, UAG, UGA | UAA, UAG, AGA, AGG trong danh sách |
| Các codon tận cùng bằng A hoặc G có cùng nghĩa | 14 trên 16 cặp | 16 trên 16 cặp |
:::

Hãy nhìn hàng cuối. Hai ngoại lệ của mã chuẩn đã biến mất trong ti thể của bạn. Trong hai bộ mã, bộ của ti thể đều đặn hơn.

## Điều còn bỏ ngỏ

Danh sách ghi AGA và AGG là từ dừng trong ti thể của động vật có xương sống. Ở người, mỗi từ ấy chỉ kết thúc một gene. MT-CO1 kết thúc bằng AGA. Ribosome dừng ở đó bằng cách nào? Thông điệp kết thúc bằng 5'-AAA UCU AGA-3' [@enahumanmito]. Năm 2010 một nhóm tìm thấy rằng ribosome trượt lùi một base, và khi ấy nó gặp UAG, một từ dừng bình thường [@temperley2010]. Năm 2023 một nhóm khác cho thấy, bằng hình ảnh của ribosome, rằng một protein gắn vào chính codon ấy và kết thúc chuỗi [@saurer2023]. Không thể cả hai đều là toàn bộ câu chuyện.

## Amino acid thứ hai mươi mốt

Trong khoảng 25 gene của chính tế bào bạn, một UGA *bên trong* thông điệp gọi amino acid selenocysteine, thứ có selenium ở chỗ của lưu huỳnh [@kryukov2003]. Trong mọi gene khác UGA là từ dừng. Chính thông điệp tạo ra khác biệt. Phía sau phần mã hoá, nó gấp thành một hình đặc biệt, và những protein gắn vào hình ấy giúp đúng RNA vận chuyển đến được ribosome [@alberts2023].

Vậy "một từ, một nghĩa" là một giả định tốt cho phép đếm trong @sec:why-two-letters-are-too-few, chứ không phải một định luật của tự nhiên.

::: check chk:g2-07-which-table
Thông điệp 5'-AUG AUA UGA CUA AGA-3' được đọc (a) trong bào tương của một tế bào người, (b) trong một ti thể người, (c) trong ti thể của một con ruồi. Những chuỗi nào được tạo ra?
:::
