---
title: Bài tập
source: content/G2-molecular-biology/05-transcription/exercises.md
source_hash: "a3bfa746"
translator: agent:g2-ch05
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:g2-05-both-ways {level=1 kind=context}
Chỗ bắt đầu của bản tin beta-globin ở người có mạch mã hoá này: 5'-ACATTTGCTTCTGACACAAC-3'.

1. Viết RNA kèm hai đầu của nó.
2. Viết mạch khuôn từ đầu 3' của nó.
3. Có người lấy nhầm mạch mã hoá làm khuôn. Hãy viết RNA mà việc đó sẽ cho, từ đầu 5' của nó. Nó khác RNA của bạn thế nào?
:::

::: exercise exr:g2-05-seconds {level=1 kind=computation}
Một polymerase của *E. coli* làm ra 47,7 chữ mỗi giây.

1. Nó cần bao lâu cho bản tin của *lpp*, dài khoảng 320 chữ?
2. Bao lâu cho một gene mã hoá 500 amino acid? Chỉ tính phần mã hoá.
3. Một bản tin có thời gian bán huỷ \qty{5}{min}. Trong thời gian ấy, một polymerase có thể làm bản tin *lpp* bao nhiêu lần?
:::

::: exercise exr:g2-05-which-polymerase {level=1 kind=context}
RNA polymerase nào của nhân tế bào người làm ra mỗi thứ sau?

1. Bản tin cho insulin.
2. RNA được cắt thành các RNA lớn của ribosome.
3. Một RNA vận chuyển.
4. Bản tin cho một protein là một phần của ribosome.
:::

::: exercise exr:g2-05-score-by-hand {level=1 kind=data}
Đây là các cặp hộp của bốn promoter ở *E. coli*, từ bảng của chương [@harley1990].

| Promoter | Hộp -35 | Số chữ ở giữa | Hộp -10 |
| --- | --- | --- | --- |
| *spc* | TACCCA | 17 | TATAAT |
| *gal* P2 | GTCACA | 16 | TATGCT |
| RNA M1 | GTGACA | 17 | TATACT |
| *rrn* X P1 | TTGTCT | 16 | TATAAT |

1. Cho mỗi promoter điểm của nó, một điểm cho mỗi chữ trùng TTGACA và TATAAT.
2. Cộng điểm của bốn hộp -35, và điểm của bốn hộp -10. Ở đây hộp nào gần trình tự liên ứng hơn?
3. Nêu mọi thay đổi đơn lẻ có thể nâng promoter của RNA M1 lên mười một điểm.
:::

::: exercise exr:g2-05-traffic {level=2 kind=estimation}
Trên các gene cho RNA ribosome, cứ 85 cặp base có một polymerase, và mỗi polymerase đi khoảng 42 chữ mỗi giây [@french1989; @gotta1991].

1. Bao nhiêu thời gian nằm giữa hai polymerase đi qua cùng một điểm?
2. Bao nhiêu RNA đã xong rời một gene trong một phút?
3. Một tế bào có bảy nhóm gene như thế. Để phân chia, nó phải thêm 20 000 ribosome (con số làm tròn), mỗi ribosome có mỗi loại RNA một bản. Với một bản của mỗi nhóm, việc đó mất bao nhiêu phút? Điều này nói gì về số bản sao trong một tế bào phân chia sau mỗi 20 đến 30 phút?
:::

::: exercise exr:g2-05-find-the-hairpin {level=2 kind=data}
Ở *E. coli*, bản tin ngắn trước các gene *thr* kết thúc như sau (mạch mã hoá):

5'-GCCCGCACCTGACAGTGCGGGCTTTTTTTTT-3'

1. Viết RNA. Tìm thân dài nhất mà hai nửa của nó bắt cặp không lỗi nào, và nêu vòng.
2. Thân có bao nhiêu cặp G với C?
3. So nó với thân của *lpp* trong @fig:g2-05-terminator. Điều gì ủng hộ thân này, điều gì ủng hộ thân kia, nếu bạn hỏi thân nào giữ chắc hơn?
4. Một thể đột biến có GCCCGCACCTGACAGTGCGGGCTTCTACGTA. Điều gì xảy ra ở chỗ này?
:::

::: exercise exr:g2-05-faults {level=2 kind=computation}
RNA polymerase của *E. coli* đặt sai 4,63 chữ trong 100 000 chữ.

1. Trung bình một bản tin với 3 072 chữ mã hoá của *lacZ* có bao nhiêu lỗi?
2. Phần nào trong các bản tin như thế không có lỗi nào? (Dùng $(1-p)^n$.)
3. Một tế bào làm 20 protein từ mỗi bản tin. Tính theo số protein, một lỗi của DNA trong gene này khác gì một lỗi trong một bản tin?
:::

::: exercise exr:g2-05-expected-by-chance {level=2 kind=derivation}
Hãy lấy một văn bản ngẫu nhiên trong đó mỗi chữ của bốn chữ có xác suất 1/4 ở mỗi chỗ.

1. Xác suất để sáu chỗ cho trước đọc là TATAAT bằng bao nhiêu?
2. Hệ gene của *E. coli* K-12 có 4 641 652 cặp base. Bạn chờ đợi bao nhiêu TATAAT trên cả hai mạch cộng lại?
3. Số đếm thật là 1 036. Hãy nêu một lí do khiến nó không nhất thiết khớp với số của bạn. Điều này có cho thấy TATAAT gây hại khi ở sai chỗ không?
:::

::: exercise exr:g2-05-two-changes {level=2 kind=context}
Một gene hầu như không được đọc, dù các hộp của nó hoàn hảo: TTGACA và TATAAT.

1. Số chữ giữa hai hộp là 21. Dùng hình dạng của sigma, hãy giải thích vì sao gene được đọc ít như vậy.
2. Bốn chữ giữa hai hộp bị lấy đi. Bạn chờ đợi điều gì?
3. Ở một gene khác, mười chữ được chèn vào giữa, nên hai hộp lại nằm ở cùng một phía của chuỗi xoắn. Bạn có chờ đợi gene được đọc nhiều không? Hãy nêu lí do.
:::

::: exercise exr:g2-05-swap {level=2 kind=context}
Bạn có enzyme lõi, sigma-70, sigma-32, và một DNA nguyên một mảnh mang hai gene. Gene A có promoter cho sigma-70. Gene B có promoter cho sigma-32.

1. Hãy điền: bạn chờ đợi RNA nào khi chỉ có lõi, khi có sigma-70, khi có sigma-32, và khi có cả hai?
2. Có cả hai, với sigma-70 nhiều gấp đôi trước, thì RNA của B được làm ít đi. Enzyme không bị hại. Điều này gợi ý gì?
3. Đối chứng nào cho bạn biết DNA còn nguyên một mảnh?
:::

::: exercise exr:g2-05-promoter-changes {level=2 kind=data}
Hộp TATA của beta-globin ở người đọc là CATAAAA, với chữ đầu tiên ở vị trí -32.

1. Chữ nào đứng ở vị trí -28?
2. Một người có thay đổi từ A thành G ở đó, trên một trong hai nhiễm sắc thể. Gene trên nhiễm sắc thể kia thì lành. Tế bào nuôi làm ra một phần tư lượng bản tin bình thường từ gene đã đổi. Tổng cộng có bao nhiêu bản tin so với hai gene lành, nếu không có gì khác thay đổi?
3. Bạn có tìm được thay đổi này bằng cách đọc trình tự của protein không? Còn bằng cách đọc bản tin?
:::

::: exercise exr:g2-05-coupled {level=2 kind=computation}
Trong một vi khuẩn, một polymerase làm ra 48 chữ mỗi giây, và một ribosome nối 16 amino acid mỗi giây. Ribosome đầu tiên bắt đầu khi đã có 100 chữ của bản tin. (Các con số làm tròn.)

1. Sau một phút, có bao nhiêu chữ nằm giữa polymerase và ribosome đầu tiên?
2. Một loại thuốc làm chậm các ribosome xuống 8 amino acid mỗi giây, và giả sử polymerase vẫn đi như trước. Sau một phút, đoạn trần dài bao nhiêu?
3. Bây giờ rho làm được gì? Bạn chờ đợi điều gì cho phần cuối của bản tin?
:::

::: exercise exr:g2-05-score-table {level=3 kind=derivation}
Một cặp hộp có mười hai chữ. Trong một văn bản ngẫu nhiên, mỗi chữ trùng với xác suất 1/4.

1. Viết xác suất để được đúng $k$ điểm, và tính xác suất để được chín điểm trở lên.
2. Với mỗi chỗ của hộp -10 có năm khoảng cách, 15 đến 19. Bạn chờ đợi khoảng bao nhiêu chỗ trong hệ gene có chín điểm trở lên? Dùng 9 283 304 chỗ.
3. Chương trình đếm được 14 257. Hãy nêu hai lí do khiến số của bạn không bằng thế.
4. Bạn chờ đợi bao nhiêu chỗ có đủ mười hai chữ? Chương trình tìm thấy một.
:::

::: exercise exr:g2-05-better-rule {level=3 kind=data}
Mở thư mục dữ liệu `data/G2/ecoli-promoters`. Nó có 53 promoter và 100 đoạn ngẫu nhiên.

1. Lấy 40 promoter và đếm từng chữ ở từng chỗ trong các hộp của chúng. Một chữ đứng ở đó càng thường thì cho nó càng nhiều điểm. Logarit của phần của nó chia cho 1/4 là một lựa chọn tốt.
2. Cho điểm 13 promoter còn lại và các đoạn ngẫu nhiên bằng quy tắc mới của bạn.
3. Chọn ngưỡng sao cho một nửa trong 13 promoter vượt qua. Phần nào của các đoạn ngẫu nhiên cũng vượt qua? Làm như thế với quy tắc đơn giản của bài thực hành.
4. Vì sao bạn không được dùng 13 promoter ấy khi đếm? Con số nhỏ 13 làm gì với câu trả lời của bạn?
:::

::: exercise exr:g2-05-plan-the-messenger {level=3 kind=context}
Bạn nghiên cứu một sinh vật đơn bào có nhân. Bạn muốn biết các bản tin của nó ở lại vài phút hay nhiều giờ. Hãy lập kế hoạch một thí nghiệm trên một trang. Nói bạn đánh dấu RNA mới hoặc chặn việc làm ra RNA thế nào, và bạn tách bản tin khỏi RNA của ribosome thế nào. Nói bạn lấy mẫu bao lâu một lần, và bạn cần hai đối chứng nào. Vẽ đồ thị mà bạn chờ đợi cho thời gian bán huỷ năm phút và cho thời gian bán huỷ năm giờ.
:::
