---
title: Vì sao hai chữ là quá ít
source: content/G2-molecular-biology/07-the-genetic-code/01-why-two-letters-are-too-few.md
source_hash: "0cb1dcb5"
translator: agent:g2-ch07
reviewed_by: ""
---

Đây là đoạn đầu của phần được dịch mã trong một gene người, beta-globin, như nó đứng trên mạch mã hoá. Bên dưới là đoạn đầu của protein mà nó đánh vần ra [@ensembl2026].

| Phân tử | Chiều | Thứ tự |
| --- | --- | --- |
| mạch mã hoá của DNA | 5' đến 3' | ATGGTGCATCTGACTCCTGAGGAGAAGTCT |
| protein | đầu amino đến đầu carboxyl | Met Val His Leu Thr Pro Glu Glu Lys Ser |

Có ba mươi base và mười amino acid. Khi có cả hai hàng trên bàn, một em học sinh cũng nói được: ba đổi một.

Khoảng năm 1960 chưa ai có cả hai hàng cho bất cứ gene nào. Protein thì đọc được, như bạn đã thấy với insulin ở Tập M1. Gene thì không. Vậy là người ta làm điều mà bạn cũng làm được với một cây bút chì: họ hỏi những quy tắc nào là *có thể*.

## Đếm số từ có thể có

Khởi đầu của bài toán là thế này. Gene là một hàng base, và có bốn loại base. Protein là một hàng amino acid, và tế bào đưa hai mươi loại vào chuỗi. Thứ tự của hàng thứ nhất ấn định thứ tự của hàng thứ hai (Chương 4, Gene và protein). Quy tắc nối hai hàng là [[genetic-code>|mã di truyền]].

Một base không thể thay cho một amino acid, vì bốn loại kí hiệu không thể gọi tên hai mươi thứ. Vậy vài base phải cùng nhau làm thành một từ. Bao nhiêu base?

::: proposition prop:g2-07-two-is-too-few (Hai chữ là quá ít, và ba chữ là đủ)
Cho một từ là một hàng $n$ base, mỗi base thuộc một trong bốn loại, và cho mỗi từ có một nghĩa. Với 20 amino acid và một kí hiệu cho chỗ hết chuỗi, ta cần 21 nghĩa khác nhau. Từ có hai base cho 16 từ, và như thế là quá ít. Từ có ba base cho 64 từ, và như thế là đủ.
:::

::: proof
*Đếm số từ.* Base thứ nhất có thể là bất kì loại nào trong bốn loại. Với mỗi loại ấy, base thứ hai cũng có thể là bất kì loại nào trong bốn loại. Vậy có $4 \times 4 = 16$ từ gồm hai base. Với mỗi từ trong 16 từ ấy, base thứ ba lại có thể là bất kì loại nào trong bốn loại, và điều này cho $16 \times 4 = 64$ từ gồm ba base.

*Hai là quá ít.* Mỗi từ có một nghĩa. Vậy 16 từ có nhiều nhất 16 nghĩa khác nhau. Nhưng ta cần 21, và $16 < 21$. Ít nhất năm nghĩa sẽ không có từ nào.

*Ba là đủ.* Vì $64 \ge 21$, ta có thể cho mỗi nghĩa trong 21 nghĩa một từ riêng, và còn dư 43 từ.
:::

Một chương trình máy tính chuyên về chứng minh có thể kiểm tra phép đếm này đến bước cuối cùng. Nó kiểm tra việc đếm chứ không kiểm tra hoá học. Có hai mươi amino acid, và mỗi từ có một nghĩa: đó là những sự thật về sinh vật. Thí nghiệm phải chứng tỏ chúng.

Phép đếm *không* nói rằng từ có ba chữ. Bốn chữ cũng được, và bảy chữ cũng được. Nó nói rằng từ có *ít nhất* ba chữ. Và nó để dư 43 từ, không hé lộ chúng làm gì. Hãy nhớ con số ấy.

## Một chữ có thể thuộc về ba từ không?

Còn một câu hỏi thứ hai trước khi ta có thể cắt thông điệp thành từ. Các từ đứng cạnh nhau, hay chúng gối lên nhau như ngói trên mái nhà?

Hãy lấy chín chữ đầu của thông điệp beta-globin, 5'-AUGGUGCAU-3'. Đứng cạnh nhau thì chúng cho ba từ: AUG, GUG, CAU. Nếu các từ gối lên nhau nhiều hết mức, một từ mới bắt đầu ở mỗi chữ: AUG, UGG, GGU, GUG, UGC, GCA, CAU. Vào những năm 1950 có người thích ý này, vì nó tiết kiệm được nhiều chỗ.

Gối lên nhau thì phải trả giá. Hai từ gối nhau đi liền nhau chỉ dùng tổng cộng bốn chữ. Vậy có $4^4 = 256$ cặp từ có thể có. Nhưng hai láng giềng trong một protein có thể là bất kì cặp nào trong $20 \times 20 = 400$ cặp. Với một bộ mã như thế, ít nhất 144 trong 400 cặp sẽ không bao giờ gặp được trong protein nào. Năm 1957 Sydney Brenner so một phép đếm kiểu này với những trình tự đã biết lúc ấy. Không bộ mã nào mà mỗi chữ thuộc về ba từ có thể tạo ra chúng [@brenner1957].

Lí do thứ hai đến từ các thể đột biến. Khi mỗi chữ thuộc về ba từ, một chữ bị đổi sẽ đổi tới ba amino acid nằm cạnh nhau. Người ta đã xử lí virus khảm thuốc lá bằng một chất làm đổi từng base đơn lẻ trong RNA của nó. Trong protein của các thể đột biến, thường chỉ một amino acid bị đổi, còn các láng giềng của nó thì không [@tsugita1960; @crick1961].

Vậy các từ đứng cạnh nhau. Chữ ở một chỗ thuộc về một từ.

::: check chk:g2-07-overlapping-change
Chữ thứ năm của 5'-AUGGUGCAU-3' đổi từ U thành C. Những từ nào đổi nếu các từ đứng cạnh nhau? Những từ nào đổi nếu mỗi chữ đều mở đầu một từ mới?
:::

## Một từ là gì ở mức phân tử

Gene có *từ*, thông điệp được *đọc*, có một bộ *mã*: đó là những cách nói ví von. Không ai đọc cả, và một base không có ý nghĩa gì. Đây là điều xảy ra.

Một ribosome giữ một [[messenger-rna|RNA thông tin]], một mạch RNA mang bản sao của gene. Ba base cạnh nhau của nó nằm lộ ra trong một cái rãnh của ribosome. Những phân tử RNA nhỏ trôi vào và trôi ra khỏi rãnh này. Mỗi phân tử mang một amino acid ở đầu xa, và có ba base của riêng nó ở đầu gần. Khi ba base ấy bắt cặp với ba base của thông điệp, phân tử ở lại đủ lâu, và amino acid của nó được nối vào chuỗi. Rồi ribosome đi tiếp ba base. RNA nhỏ ấy là một [[transfer-rna>|RNA vận chuyển]], và Chương 8, Dịch mã, nói về nó và cỗ máy của nó.

Bây giờ ta có thể đặt tên cho từ.

::: definition def:g2-07-codon (Codon) {lean="none: a term of molecular biology"}
**Codon** là một hàng ba base cạnh nhau của RNA thông tin mà ribosome lấy làm một đơn vị. Nó gọi một amino acid, hoặc nó kết thúc chuỗi. Nó được viết từ base 5' đến base 3' của nó.
:::

Chiều là quan trọng. 5'-UUG-3' và 5'-GUU-3' có cùng ba base, và chúng gọi hai amino acid khác nhau. Nếu bạn gặp một codon in không có kí hiệu, đầu 5' của nó ở bên trái.

Codon thuộc về thông điệp, nên nó được viết với U. Trong các bảng gene bạn gặp cùng những từ ấy viết với T, như ở bảng đầu mục này. Đó là mạch mã hoá của DNA, có cùng thứ tự với thông điệp.

Ta đã dùng số ba trong một định nghĩa, mà chưa hề chứng tỏ nó. Ba chữ là từ ngắn nhất làm được việc, và chưa có tế bào nào hứa sẽ dùng từ ngắn nhất. Mục tiếp theo cho thấy người ta đã tìm ra bằng cách nào.
