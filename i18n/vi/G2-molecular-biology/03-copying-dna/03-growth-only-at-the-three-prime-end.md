---
title: Chỉ dài ra ở đầu 3'
source: content/G2-molecular-biology/03-copying-dna/03-growth-only-at-the-three-prime-end.md
source_hash: "720f8297"
translator: agent:g2-ch03
reviewed_by: ""
---

St Louis, giữa những năm 1950. Trong một ống nhỏ có dịch của những tế bào *E. coli* đã vỡ, một nhúm muối magnesium và một ít DNA. Một giọt nguyên liệu phóng xạ được cho vào. Sau nửa giờ, người ta cho acid vào ống. DNA dài kết lại thành một đám mây trắng, còn các viên gạch rời ở lại trong nước. Máy đếm kêu lách tách trên đám mây trắng, lúc đầu rất khẽ. Vậy một số viên gạch rời đã trở thành một phần của DNA dài, ở ngoài mọi tế bào sống.

Arthur Kornberg và các cộng sự bỏ ra nhiều năm cho enzyme đứng sau những tiếng lách tách ấy. Họ tinh sạch nó và đặt tên nó theo việc nó làm.

::: definition def:g2-03-dna-polymerase (DNA polymerase) {lean="none: an enzyme named by its reaction"}
**DNA polymerase** là enzyme gắn các nucleotide vào đầu 3' của một mạch DNA. Mỗi nucleotide mới là bạn ghép cặp của chữ kế tiếp trên một mạch khuôn.
:::

## Trong ống phải có gì

::: evidence ev:g2-03-four-letters (Enzyme này sao chép, hay chỉ nối?)
*Câu hỏi.* Enzyme xâu các viên gạch lại theo thứ tự tuỳ ý, hay nó cần một DNA để đọc?

*Phương pháp.* Robert Lehman, Maurice Bessman, Ernest Simms và Arthur Kornberg trộn enzyme đã tinh sạch với các viên gạch, trong đó một loại phóng xạ. Họ đo bao nhiêu nhãn đi vào DNA dài [@lehman1958; @bessman1958].

*Đối chứng.* Cũng ống ấy nhưng mỗi lần bỏ đi một thứ: không có DNA, không có magnesium, không có enzyme, hoặc chỉ có ba loại viên gạch thay vì bốn.

*Kết quả.* Chỉ hỗn hợp đầy đủ mới cho tín hiệu mạnh. Phải có DNA. Phải có đủ bốn loại viên gạch, mỗi viên mang ba phosphate [@alberts2023].

*Loại trừ.* Một enzyme gặp gì nối nấy.

*Còn bỏ ngỏ.* Thí nghiệm không cho thấy chính enzyme này sao chép nhiễm sắc thể trong tế bào. Không phải nó, như @sec:short-pieces-on-one-strand sẽ kể.
:::

Các viên gạch là deoxynucleoside triphosphate: một base, một đường và ba nhóm phosphate xếp hàng. Bốn loại được viết là dATP, dGTP, dCTP và dTTP. Phosphate cạnh đường gọi là alpha, kế đó là beta, và cuối cùng là gamma.

## Một chữ được gắn vào

Đầu của một mạch đang dài ra mang một nhóm OH tự do ở carbon 3' của đường cuối cùng. Đây là đầu mà chữ kế tiếp được gắn vào. Bước này là một [[one-step-substitution|phản ứng thế]] ở phosphorus, và bạn đã biết các vai của nó từ Tập F3: oxygen của nhóm OH là [[nucleophile|tác nhân ái nhân]], còn hai phosphate đi cùng nhau là [[leaving-group|nhóm rời đi]]. @fig:g2-03-add-a-unit cho thấy bước ấy trước và sau.

Bốn việc xảy ra, lần lượt từng việc:

1. **Khớp.** Một triphosphate trôi vào enzyme và nằm xuống đối diện chữ kế tiếp của mạch khuôn. Phần lớn những kẻ ghé vào không khớp, và lại trôi đi. Nếu cặp đúng, enzyme khép lại quanh nó.
2. **Tấn công.** Oxygen của nhóm OH ở 3' tấn công phosphorus alpha. Hai ion magnesium giữ các nhóm vào chỗ. Chúng còn kéo bớt điện tích khỏi các oxygen, làm cho việc tấn công dễ hơn.
3. **Rời đi.** Liên kết giữa phosphate alpha và beta đứt. Phosphate beta và gamma cùng nhau rời đi, dưới dạng pyrophosphate.
4. **Đi tiếp.** Chữ mới giờ được nối vào mạch bằng một [[phosphodiester-bond|liên kết phosphodiester]]. Nó mang theo nhóm OH ở 3' tự do của chính nó. Enzyme mở ra, trượt một chữ dọc mạch khuôn, và chờ chữ kế tiếp.

::: figure fig:g2-03-add-a-unit {fig=g2-03-add-a-unit width=1 alt="Trước: đường cuối cùng của mạch đang dài ra có một nhóm OH tự do ở carbon 3 phẩy. Bên cạnh là một nucleotide mang ba phosphate alpha, beta và gamma. Một mũi tên cong đi từ oxygen của nhóm OH đến phosphorus alpha, mũi tên thứ hai từ liên kết giữa alpha và beta đến oxygen nằm giữa chúng. Sau: một phosphate nối hai đường, pyrophosphate đã rời đi, và nucleotide mới mang một nhóm OH tự do ở 3 phẩy."}
Một nucleotide được gắn vào. Mạch khuôn không được vẽ, các hydrogen trên carbon cũng vậy. Oxygen màu đỏ là nguyên tử tấn công.
:::

Hãy theo dõi oxygen màu đỏ. Nó thuộc về đầu cũ, và nó ở lại trong cây cầu giữa hai đường.

Lực đẩy từ đâu ra? Viên gạch mới đến tự trả tiền cho liên kết của mình. Ba phosphate cạnh nhau, đều mang điện tích âm, đẩy nhau, và khi hàng ấy bị bẻ gãy thì năng lượng được giải phóng. Rồi một enzyme khác dùng nước cắt pyrophosphate thành hai phosphate đơn. Phản ứng ngược cần có pyrophosphate, mà gần như chẳng còn lại bao nhiêu.

::: example ex:g2-03-write-the-copy (Viết điều enzyme viết)
Một mạch khuôn đọc là 3'-TACGGATCA-5'. Mạch dài ra trên nó đã đến 5'-ATGC. Những viên gạch nào được gắn vào tiếp theo, và theo thứ tự nào?

Mạch đã có bốn chữ, đối diện T, A, C và G. Các chữ kế tiếp của mạch khuôn là G, A, T, C, A. Bạn của chúng là C, T, A, G, T.

Vậy enzyme lấy dCTP, dTTP, dATP, dGTP và dTTP. Mạch trở thành 5'-ATGCCTAGT-3'. Mỗi bước giải phóng một pyrophosphate, tất cả là năm.

Hãy nhìn các chiều. Mạch mới dài ra từ 5' đến 3', còn mạch khuôn được đọc từ 3' đến 5'.
:::

## Một bàn tay giữ lấy cái đầu

Năm 1998 Ying Li, Sergey Korolev và Gabriel Waksman bắt gặp một polymerase đang làm việc, hay gần như thế [@li1998]. Enzyme này đến từ *Thermus aquaticus*, một vi khuẩn của suối nước nóng. @fig:g2-03-polymerase-hand vẽ nó từ vị trí các nguyên tử. Trông nó giống một bàn tay phải khép hờ. Chuỗi xoắn kép nằm trong lòng bàn tay, ngón cái nghiêng bên trên, và các ngón khép lại quanh viên gạch mới.

::: figure fig:g2-03-polymerase-hand {fig=g2-03-polymerase-hand width=1 alt="Chuỗi của một DNA polymerase là một đường rối mang hình một bàn tay phải khép hờ. Giữa ngón cái ở một bên và các ngón ở bên kia là một chuỗi xoắn kép ngắn. Đầu của đoạn mồi và triphosphate, tô màu nhấn, gặp nhau ở lòng bàn tay, nơi có hai ion magnesium."}
Một DNA polymerase cùng với mạch khuôn, mạch đang dài ra và triphosphate, vẽ từ mục 3KTQ của Protein Data Bank. Chuỗi của protein màu tím. Phần nhạt ở dưới không tham gia vào bước này.
:::

Làm sao chụp được một bước chỉ kéo dài một phần nghìn giây? Ba tác giả lấy đi một nguyên tử. Đường cuối cùng của mạch đang dài ra có một H ở chỗ của nhóm OH 3'. Triphosphate đến, các ngón khép lại, các ion kim loại vào chỗ, và không có gì xảy ra nữa. Không có oxygen nào để tấn công. Vì thế tinh thể cho thấy enzyme đang chờ, với mọi bộ phận đúng chỗ. Nhóm OH ở 3' không phải một chi tiết nhỏ của hình vẽ. Nó là chỗ mà mạch dài ra.

::: principle prin:g2-03-three-prime (Dài ra ở đầu 3') {scope="Các DNA polymerase và RNA polymerase sao chép gene và bộ gene, trong tế bào và ở virus. Ligase nối cả mạch với nhau và là chuyện khác." evidence=ev:g2-03-pulse-and-direction lean="none: a statement about enzymes, found by experiment"}
Một mạch DNA hay RNA chỉ dài ra ở đầu 3' của nó. Mạch mới được viết từ 5' đến 3', còn mạch khuôn được đọc từ 3' đến 5'.
:::

Bằng chứng rằng điều này đúng trong tế bào sống sẽ đến ở @sec:short-pieces-on-one-strand.

## Vì sao không phải ở đầu kia?

Hoá học không cấm việc dài ra ở đầu 5'. Người ta vẽ được nó. Khi ấy chính *mạch* sẽ mang ba phosphate trên chữ cuối của nó, và viên gạch mới đến mang nhóm OH. Vì sao không enzyme nào sao chép một bộ gene lại làm như thế?

Hãy nghĩ đến một chỗ sai. Thỉnh thoảng một chữ sai được gắn vào. Nhiều DNA polymerase có một trung tâm hoạt động thứ hai để cắt chữ cuối ấy đi, rồi mạch lại dài ra tiếp. Sau nhát cắt là một đầu 3' bình thường với nhóm OH, và viên gạch kế tiếp mang theo ba phosphate của nó. Bây giờ thử với cách kia. Ba phosphate đã vào cùng với chữ sai, và chúng ra đi cùng với nó. Cái đầu còn lại không có phosphate nào, và mạch bị kẹt. Một mạch dài ra ở đầu 3' thì sửa được, và không phải trả thêm gì cho việc ấy. Đây là một lập luận, không phải một phép đo. Tập G9 kể mỗi kiểu sửa xảy ra thường xuyên đến đâu.

::: check chk:g2-03-label-which-phosphate
Bạn muốn một mạch mới trở nên phóng xạ, và bạn mua được dATP có ³²P ở phosphate alpha, beta hoặc gamma. Bạn cần loại nào, và điều gì xảy ra với hai loại kia?
:::

::: check chk:g2-03-no-oxygen
Một phần nhỏ dCTP trong ống không có OH ở carbon 3'. Điều gì xảy ra với một mạch nhận phải viên gạch như thế, và bạn thấy gì khi xếp mọi mạch trong ống theo chiều dài?
:::
