---
title: Bài tập
source: content/G2-molecular-biology/08-translation/exercises.md
source_hash: "42ce4e6e"
translator: agent:g2-ch08
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:g2-08-write-anticodons {level=1 kind=context}
Sau codon mở đầu, mRNA của beta-globin người đi tiếp với 5'-GUG CAU CUG ACU-3'.

1. Hãy viết cho mỗi codon một anticodon có ba cặp thông thường, từ 5' đến 3'.
2. Codon nào trong bốn codon còn được đọc bởi một anticodon bắt đầu bằng G? Hãy viết anticodon ấy.
:::

::: exercise exr:g2-08-what-does-it-read {level=1 kind=context}
Theo các quy tắc của Crick, mỗi anticodon đọc những codon nào, và chúng nghĩa là amino acid nào? Các anticodon được viết từ 5' đến 3'.

1. UUU
2. GCC
3. IGC
4. CAU
:::

::: exercise exr:g2-08-order-the-round {level=1 kind=context}
Hãy xếp các việc sau của một vòng theo thứ tự, và với mỗi việc nói GTP có bị cắt không.

- tRNA trống rời vị trí E.
- Chuỗi chuyển sang amino acid ở vị trí A.
- Một tRNA đã nạp được thử ở vị trí A.
- Ribosome dịch đi ba base.
:::

::: exercise exr:g2-08-time-for-titin {level=1 kind=computation}
Titin của cơ người có 34 350 amino acid.

1. Một ribosome cần bao lâu với 5,6 amino acid mỗi giây?
2. Bao lâu với 17 mỗi giây?
3. Các ribosome đứng cách nhau 100 base. Có bao nhiêu chiếc trên mRNA, nếu mọi codon của nó đều đang được dùng?
:::

::: exercise exr:g2-08-mistakes {level=1 kind=computation}
Giả sử ribosome của một tế bào sai một lần trong 1 000 amino acid. Một protein có 300 amino acid.

1. Phần nào của các chuỗi không có lỗi?
2. Bạn chờ đợi bao nhiêu lỗi trong 1 000 chuỗi cộng lại?
3. Vì sao số chuỗi hỏng nhỏ hơn câu trả lời của bạn ở câu 2?
:::

::: exercise exr:g2-08-read-the-counts {level=2 kind=data}
Bảng này có các số đếm của bài báo năm 1962 [@chapeville1962].

| tRNA là gì và mang gì | mRNA | Số đếm khi không có mRNA | Số đếm khi có mRNA |
| --- | --- | --- | --- |
| tRNA cho phenylalanine, mang phenylalanine | U | 108 | 775 |
| như trên, đã lắc với nickel | U | 111 | 782 |
| tRNA cho cysteine, mang cysteine | U và G | 162 | 508 |
| tRNA cho alanine, mang alanine | U và G | 158 | 169 |
| tRNA cho cysteine, đã lắc với nickel | U và G | 67 | 527 |

1. Với mỗi hàng, tính xem mRNA làm số đếm tăng bao nhiêu lần.
2. Hai hàng nào cho thấy nickel không làm hại RNA?
3. Hàng nào sẽ khác đi nếu ribosome đọc amino acid, và nó sẽ cho thấy gì?
:::

::: exercise exr:g2-08-any-load {level=2 kind=context}
Bạn có một công cụ đặt được bất cứ amino acid nào lên bất cứ tRNA nào. Bạn cũng có một dịch chiết làm ra một protein ngắn đã biết từ mRNA của nó. Protein có glycine ở vị trí 12 và không ở đâu khác.

1. Hãy lập một phép thử: ribosome đọc tRNA hay đọc hàng của nó? Bạn nạp gì cho tRNA nào?
2. Viết kết quả bạn chờ đợi cho mỗi ý tưởng trong hai ý tưởng.
3. Nêu hai đối chứng và nói mỗi đối chứng sẽ bắt được điều gì.
:::

::: exercise exr:g2-08-twenty-two {level=2 kind=derivation}
Trong ti thể của bạn, một tRNA có U ở vị trí thứ nhất của anticodon đọc cả bốn codon của một nhóm, khi chúng có một nghĩa. Mã của ti thể có tám nhóm như thế. 28 codon còn lại cho amino acid làm thành 14 nhóm hai codon.

1. Chứng tỏ rằng 22 tRNA là đủ.
2. Trong 64 codon còn thừa bao nhiêu, và chúng làm gì?
3. Vì sao không dùng được một tRNA như thế cho các codon của histidine và glutamine, CAU, CAC, CAA và CAG?
:::

::: exercise exr:g2-08-two-choices {level=2 kind=computation}
Một ribosome gặp 900 tRNA đúng và 900 tRNA sai. Ở lần thử thứ nhất, cứ 30 tRNA sai thì 1 lọt qua, còn tRNA đúng qua hết. Mỗi tRNA lọt qua tốn một GTP. Ở lần thử thứ hai, lại cứ 30 tRNA sai thì 1 lọt qua, và 95 trong 100 tRNA đúng. Đây là những con số tưởng tượng.

1. Có bao nhiêu amino acid đúng và bao nhiêu amino acid sai đi vào chuỗi?
2. Phần của lỗi là bao nhiêu? Nó sẽ là bao nhiêu nếu chỉ có lần thử thứ nhất?
3. Mỗi amino acid đi vào thì tốn bao nhiêu GTP?
:::

::: exercise exr:g2-08-strings-of-ribosomes {level=2 kind=data}
Một dịch chiết hồng cầu non được quay qua dung dịch đường. Các số là tưởng tượng, gần với số thật. Nhãn là một amino acid đã ở trong tế bào một phút.

| Số ribosome trên một xâu | Phần của mọi ribosome (%) | Nhãn (số đếm) |
| --- | --- | --- |
| 1 | 10 | 50 |
| 2 | 5 | 90 |
| 3 | 10 | 270 |
| 4 | 20 | 730 |
| 5 | 40 | 1 850 |
| 6 | 15 | 830 |

1. Tính số đếm cho mỗi phần trăm ribosome. Hàng thứ nhất có gì lạ?
2. Xâu nào hay gặp nhất, nếu đếm *mRNA* chứ không đếm ribosome? Bỏ qua các ribosome đơn lẻ.
3. Vẽ bảng mà bạn chờ đợi khi một chút enzyme cắt RNA được thêm vào trước.
:::

::: exercise exr:g2-08-find-the-stem {level=2 kind=data}
Bốn RNA tưởng tượng làm cùng một việc ở bốn vi khuẩn. Chúng được viết từ 5' đến 3', có khoảng trống sau mỗi quãng.

- A: GCAU UUCAA AUGC
- B: GGAU UACGA AUCC
- C: CCGU UUGAA ACGG
- D: GCGU UUCGA ACGC

1. Những vị trí nào bắt cặp với nhau? Đánh số các vị trí từ 1 đến 13.
2. Bốn trình tự cho bằng chứng về những cặp nào, vì cả hai chữ cùng đổi?
3. Một người bạn nói rằng cặp vị trí 4 và 10 được chứng minh tốt nhất, vì nó không bao giờ đổi. Bạn trả lời thế nào?
:::

::: exercise exr:g2-08-enough-ribosomes {level=2 kind=estimation}
Một tế bào *E. coli* có khoảng 3 triệu phân tử protein, mỗi phân tử khoảng 300 amino acid. Trước khi phân chia, nó phải làm lại tất cả một lần nữa.

1. 30 000 ribosome cần bao lâu cho việc này với 17 amino acid mỗi giây?
2. Nó cần bao nhiêu ribosome để xong trong 20 phút?
3. So sánh với khoảng số ribosome của một tế bào ở @sec:translation-across-scales.
:::

::: exercise exr:g2-08-a-new-letter {level=3 kind=context}
Có người muốn *E. coli* đặt một amino acid thứ 21 vào một chỗ đã chọn của một protein vô hại. Codon UAG phải gọi nó. Hãy lập kế hoạch trên giấy xem tế bào phải có thêm những phân tử nào.

1. Cần tRNA nào? Hãy viết anticodon của nó.
2. Synthetase mới phải làm gì, và không bao giờ được làm gì? Hãy liệt kê bốn cách ghép tRNA cũ và mới với các amino acid cũ và mới.
3. Phân tử nào của tế bào tranh codon UAG, và cái gì được làm ra khi nó thắng?
:::

::: exercise exr:g2-08-model-of-a-pulse {level=3 kind=derivation}
Một chuỗi được làm với tốc độ đều từ đầu N, trong thời gian $T$. Nhãn được cho trong thời gian $\tau$, ngắn hơn $T$. Chỉ xét những chuỗi được làm xong trong thời gian này. Gọi $x$ là vị trí dọc theo chuỗi, từ 0 ở đầu N đến 1 ở đầu C.

1. Một chuỗi xong vào thời điểm $t$ sau khi nhãn đến. Nó có nhãn từ vị trí $x$ nào trở đi?
2. Chứng tỏ rằng phần của các chuỗi đã xong có nhãn ở vị trí $x$ là $1-(1-x)T/\tau$, và là 0 ở chỗ biểu thức này âm.
3. Vẽ đường cong cho $\tau = T/2$ và cho $\tau = T/4$. So sánh với @fig:g2-08-dintzis.
4. Đường cong thành gì khi nhãn ở lại lâu hơn $T$ rất nhiều?
:::

::: exercise exr:g2-08-fold-a-trna {level=3 kind=data}
Đây là tRNA cho glutamine của *E. coli*, như đọc được trong mục 1GTR [@rould1991]. Chữ thứ nhất thiếu trong tinh thể, nên hàng chữ bắt đầu bằng chữ số 2. Nó được viết từ 5' đến 3', không ghi dấu cho những chữ đã sửa.

GGGGUAUCGCCAAGCGGUAAGGCACCGGAUUCUGAUUCCGGCAUUCCGAGGUUCGAAUCCUCGUACCCCAGCCA

1. Chép nó lên giấy kẻ ô. Tìm đầu 3' và bốn chữ còn để tự do.
2. Tìm thân nối hai đầu, rồi thân dưới, rồi hai thân còn lại.
3. Đánh dấu anticodon. Nó đọc những codon nào?
4. Trong một thân có hai chữ đối diện nhau mà không bắt cặp được. Hai chữ nào?
:::
