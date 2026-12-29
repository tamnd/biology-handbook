---
title: Lời giải
source: content/F6-programming-for-biologists/08-sequences/solutions.md
source_hash: "100afeb3"
translator: agent:f6-ch08
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

::: answer chk:f6-08-ready
1. `s[0]` là chữ P, được lưu dưới dạng một con số. `s[1:3]` là `"ET"`, các chữ cái có chỉ số 1 và 2.
2. Số 0 trong `n` và `false` trong `ok`. Giá trị thứ hai cho bạn biết số 0 ấy không phải là một số đếm.
3. Nó xem lỗi có phải là `nil` không. Nếu không phải, kết quả còn lại không có ý nghĩa.
4. Điều chương trình cho ra với một đầu vào, và điều nó phải cho ra, được tính bằng một cách khác.
5. Khác biệt có thể lớn đến đâu do ngẫu nhiên, khi các nhãn không liên quan gì đến các giá trị.
:::

## Tự kiểm tra

::: answer chk:f6-08-join
Những codon nằm vắt qua chỗ kết thúc dòng. Nếu một dòng kết thúc bằng `AT` và dòng sau bắt đầu bằng `G`, giữa chúng có một dấu xuống dòng.
:::

::: answer chk:f6-08-lower-case
Cả bốn số đếm đều là 0, còn `other signs` bằng toàn bộ độ dài. `strings.ToUpper` đổi chữ thường thành chữ hoa.
:::

::: answer chk:f6-08-window-size
Bạn thấy được những chi tiết nhỏ hơn, chẳng hạn rìa của một gene đơn lẻ. Nhưng một tỉ lệ tính từ 50 chữ cái nhảy lên nhảy xuống do ngẫu nhiên, như mọi mẫu nhỏ.
:::

::: answer chk:f6-08-two-parts
Khoảng 0,56 nhân 5 000, tức là 2 800. Số đếm chính xác là 2 798.
:::

::: answer chk:f6-08-by-hand
`TGTAATC`. Các chữ cặp đôi là `CTAATGT`, và đọc từ đầu kia chúng cho `TGTAATC`.
:::

::: answer chk:f6-08-good-known-answer
Nó phát hiện được một chương trình chỉ đổi chữ, hoặc một chương trình chỉ quay ngược: cả hai đều cho `CTTAAG`. Nhưng nó bỏ sót một chương trình trả lại nguyên đầu vào, vì `GAATTC` là trình tự bổ sung đảo ngược của chính nó. Hãy lấy `GATTACA` hoặc `ATGCA`, ở đó mỗi lỗi cho một văn bản khác.
:::

::: answer chk:f6-08-three-frames
Khung 2: TGG CTT GGT, và còn lại hai chữ cái. Khung 3: GGC TTG GTA, và còn lại một chữ cái. Mỗi khung có ba codon trọn vẹn.
:::

::: answer chk:f6-08-ways-to-write
Ba. M chỉ có ATG, W chỉ có TGG, và có ba codon dừng, nên $1 \times 1 \times 3 = 3$.
:::

::: answer chk:f6-08-end-of-frame
Mười codon là 30 chữ cái, từ 16 đến 45. Codon dừng bắt đầu ở chữ cái thứ 46 và kết thúc ở chữ cái thứ 48.
:::

::: answer chk:f6-08-least
Cả hai. Giới hạn thấp hơn để các gene ngắn lọt vào, và cũng để lọt vào nhiều khung ngắn sinh ra do ngẫu nhiên. Với 50 codon, chương trình tìm thấy 186 khung, và 61 khung trong số đó kết thúc tại codon dừng của một gene.
:::

::: answer chk:f6-08-expected-by-chance
Hai điều. Ngẫu nhiên không phải là lời giải thích khác duy nhất: một số khung là cái bóng của một gene trên mạch kia. Và con số 10 là một giá trị trung bình, nên trong một văn bản, số khung do ngẫu nhiên có thể là 5 hoặc 15.
:::

::: answer chk:f6-08-more-stops
Hiếm hơn. Các codon dừng TAA, TAG và TGA chỉ có hai chữ G trong chín chữ cái của chúng. Khi ít A và T hơn, chúng xuất hiện thưa hơn, nên các khung mở do ngẫu nhiên dài hơn, và một giới hạn vốn tốt cho lambda sẽ để lọt nhiều khung như thế hơn.
:::

::: answer chk:f6-08-scale-of-chance
Hai trăm thì không đủ. Ở 100 codon có khoảng 920 khung. Thêm một trăm codon nữa là nhân với 0,0082, cho ra 7 hoặc 8. Thêm năm mươi codon nữa là nhân với 0,091, cho ra khoảng 0,7. Vì thế 250 codon là vừa phải, nếu các chữ cái nằm theo thứ tự ngẫu nhiên.
:::

## Nhớ lại

::: answer chk:f6-08-recall
1. Chương trình dừng lại với một thông báo, vì không có chữ cái nào mang chỉ số 5. Chữ cái cuối có chỉ số 4.
2. Cách thứ nhất dừng lại sau chữ cái cuối. Cách thứ hai đi quá một bước.
3. Số 0 trông giống một câu trả lời, và bước tiếp theo sẽ dùng nó. Không ai nhầm một giá trị lỗi với một câu trả lời.
4. Nó cũng có thể thay đổi, vì cả hai cùng nhìn vào những ô ấy.
5. `true` khi map có một mục cho ATG, và `false` khi không có.
6. Nó cho thấy chương trình trả lời đúng với các đầu vào của bài kiểm thử. Nó không nói gì về các đầu vào khác.
7. Nó đóng tệp khi hàm kết thúc, dù hàm kết thúc theo cách nào.
8. Mỗi hàng một dòng, kèm lí do.
9. Các giá trị và cỡ của các nhóm giữ nguyên. Mối liên kết giữa một nhãn và giá trị của nó bị phá huỷ.
10. Dãy liên tiếp dài nhất trong nhiều lần thử thì dài ngay cả khi chỉ do ngẫu nhiên. Không có số lần thử, người đọc không đánh giá được nó.
:::

## Bài tập

::: answer exr:f6-08-fasta-by-hand
1. `end of a phage` và `GGGCGGCGACCT`. 2. 31 kí tự. 3. `CGG`, `GGC`, `ACC` và `CCT`.
:::

::: solution exr:f6-08-fasta-by-hand
Dòng đầu có 15 kí tự, tính cả dấu `>` và ba dấu cách. Các dòng sau có 5, 5 và 2 chữ cái, và thêm vào đó là bốn dấu kết thúc dòng: 15 + 12 + 4 = 31. Hai mẩu nằm vắt qua chỗ nối thứ nhất, `CGG` và `GGC`, và hai mẩu qua chỗ nối thứ hai, `ACC` và `CCT`.
:::

::: answer exr:f6-08-other-strand-by-hand
`TTACGGCAT`. Các codon là TTA, CGG và CAT, và không codon nào là codon mở đầu hay codon dừng.
:::

::: solution exr:f6-08-other-strand-by-hand
Các chữ cặp đôi của `ATGCCGTAA` là `TACGGCATT`. Quay ngược lại, chúng cho `TTACGGCAT`. TTA đứng đối diện codon dừng TAA, và CAT đứng đối diện codon mở đầu ATG. Vì thế một gene trên mạch kia, nhìn trên mạch này, giống một đoạn bắt đầu bằng TTA, CTA hoặc TCA và kết thúc bằng CAT.
:::

::: answer exr:f6-08-step-of-one
1. `ATG TGG GGC GCT CTT TTG TGG GGT GTA TAA`. 2. Viết `i += 3` thay cho `i++`. 3. Có: nó chứa các codon của cả ba khung.
:::

::: solution exr:f6-08-step-of-one
Ngón tay dịch mỗi lần một chữ cái, nên mỗi mẩu có chung hai chữ cái với mẩu đứng trước. Các mẩu 1, 4, 7 và 10 là các codon của khung 1: ATG, GCT, TGG và TAA.
:::

::: answer exr:f6-08-three-frames-by-hand
Khung 1: `MAW*`. Khung 2: `WLG`. Khung 3: `GLV`. Khung 1 có thể là phần cuối của một gene, vì nó có một codon dừng.
:::

::: solution exr:f6-08-three-frames-by-hand
Khung 1 có ATG GCT TGG TAA, khung 2 có TGG CTT GGT và khung 3 có GGC TTG GTA. Hai khung sau không có codon dừng, nên chúng có thể là phần giữa của một gene, nhưng không phải phần cuối.
:::

::: answer exr:f6-08-read-the-windows
1. Cửa sổ thứ sáu, từ chữ cái thứ 25 001, với 39,9 phần trăm; khoảng 3 005 chữ cái là A hoặc T. 2. Có 27 dấu, và `int` cắt bỏ phần lẻ của 27,98. 3. Cửa sổ cuối ngắn hơn các cửa sổ khác nhưng có sức nặng như chúng trong trung bình thường. Trung bình là 49,7 còn tỉ lệ là 49,9 phần trăm, nên ở đây chênh lệch nhỏ.
:::

::: solution exr:f6-08-read-the-windows
Nếu 39,9 phần trăm là G hoặc C thì 60,1 phần trăm là A hoặc T, và 0,601 nhân 5 000 là 3 005. Số 56,0 ở dòng đầu là 55,96 đã làm tròn, và một nửa của nó là 27,98. Muốn có trung bình đúng, mỗi cửa sổ cần một trọng số bằng số chữ cái của nó.
:::

::: answer exr:f6-08-four-replacements
`AACCA`. Dòng thứ hai đổi các chữ T mới trở lại thành A, và dòng thứ tư làm điều tương tự với G.
:::

::: solution exr:f6-08-four-replacements
Hãy theo dõi văn bản: `ATGCA`, rồi `TTGCT`, rồi `AAGCA`, rồi `AAGGA`, rồi `AACCA`. Một cách sửa là dùng chữ thường cho các chữ mới: đổi A thành `t`, T thành `a`, C thành `g`, G thành `c`, và cuối cùng gọi `strings.ToUpper`. Bước sau không tìm thấy một chữ thường.
:::

::: answer exr:f6-08-how-many-texts
1. $3 \times c_1 \times c_2 \times \dots \times c_n$. 2. $3 \times 1 \times 4 \times 2 = 24$.
:::

::: solution exr:f6-08-how-many-texts
Codon cho một vị trí có thể được chọn mà không cần để ý đến các vị trí khác. Mỗi lựa chọn cho amino acid thứ nhất đi được với mỗi lựa chọn cho amino acid thứ hai, nên các con số nhân với nhau. Thừa số 3 là dành cho ba codon dừng.
:::

::: answer exr:f6-08-scissors
1. `GAATTC` là trình tự bổ sung đảo ngược của chính nó, nên một chỗ cắt trên mạch này cũng là một chỗ cắt trên mạch kia, ở cùng vị trí. 2. Sáu mảnh từ năm vết cắt, dài 21 226, 4 878, 5 643, 7 421, 5 804 và 3 530 chữ cái. 3. Khoảng 12.
:::

::: solution exr:f6-08-scissors
Chương trình là `c08sol1`. Sáu mảnh cộng lại được 48 502, đúng độ dài của hệ gene. Với câu hỏi thứ ba, một vị trí có chỗ cắt với xác suất $(1/4)^6 = 1/4096$, và 48 497 vị trí chia cho 4 096 được 11,8. Phage chỉ có 5.
:::

::: answer exr:f6-08-same-from-both-ends
Trong một trình tự có số chữ cái lẻ, chữ cái ở giữa sẽ phải là chữ cặp đôi của chính nó, và không chữ cái nào như thế. Có 64 trình tự như vậy gồm 6 chữ cái.
:::

::: solution exr:f6-08-same-from-both-ends
Giả sử trình tự có $L$ chữ cái và bằng trình tự bổ sung đảo ngược của nó. Khi đó chữ cái ở vị trí $i$ là chữ cặp đôi của chữ cái ở vị trí $L + 1 - i$. Nếu $L$ lẻ, hãy lấy vị trí chính giữa $i = (L+1)/2$. Ở đó $L + 1 - i = i$, nên chữ cái ở đó là chữ cặp đôi của chính nó. Không chữ cái nào như vậy, nên $L$ chẵn. Với $L = 6$, bạn được chọn tuỳ ý ba chữ cái đầu, và ba chữ cái cuối khi đó đã được định sẵn: chúng là các chữ cặp đôi theo thứ tự ngược lại. Như thế có $4^3 = 64$ trình tự.
:::

::: answer exr:f6-08-we-found-67-genes
Chẳng hạn: "Chương trình của bạn tìm thấy 67 khung mở có ít nhất 100 codon, và như thế không giống với 67 gene. So với bản ghi, 46 khung kết thúc tại codon dừng của một gene, 21 khung thì không, và 19 gene đã biết không có trong danh sách của bạn. Xin hãy cho biết quy tắc tìm kiếm của bạn, và gọi các khung ấy là ứng viên."
:::

::: solution exr:f6-08-we-found-67-genes
Hai con số gần bằng nhau, 67 và 66, có thể che giấu hai danh sách khác nhau ở nhiều chỗ. Vì thế đừng bao giờ chỉ so sánh các số đếm, hãy so sánh các danh sách.
:::

::: answer exr:f6-08-read-a-stranger
1. Nó cho 1. 2. Số chỗ mà một chữ C có ngay sau nó một chữ G trên cùng một mạch. 3. Một cái tên như `countCG`. Số đếm cho mạch kia cũng bằng như thế.
:::

::: solution exr:f6-08-read-a-stranger
Ngón tay `k` bắt đầu từ 1, để `s[k-1]` tồn tại. Với `ATGCGC`, nó xét các cặp AT, TG, GC, CG và GC, và một trong số đó là CG. Một chú thích có thể viết: "countCG counts each C followed by G, from 5' to 3'." Trình tự bổ sung đảo ngược của `CG` là `CG`, nên mỗi chỗ như thế cũng là một chỗ như thế trên mạch kia.
:::

::: answer exr:f6-08-two-genes-one-piece
1. 26 chữ cái, trong hai khung khác nhau. 2. 606 chữ cái, trong cùng một khung. Protein của `nu3` giống hệt 201 amino acid cuối của protein của `C`. 3. Cả hai có cùng một codon dừng, và quy tắc của ta ghi một khung cho mỗi codon dừng, tính từ ATG đầu tiên.
:::

::: solution exr:f6-08-two-genes-one-piece
`A` bắt đầu ở 711 còn `nu1` kết thúc ở 736, và 736 - 711 + 1 = 26. Hai điểm bắt đầu cách nhau 711 - 191 = 520 chữ cái. Số này không phải bội của 3, vì 3 nhân 173 là 519, nên hai khung khác nhau. Với `C` và `nu3`, hai điểm bắt đầu cách nhau 5 132 - 4 418 = 714 = 3 nhân 238, nên khung là một. 606 chữ cái là 202 codon, codon cuối là codon dừng. Khi một ATG thứ hai xuất hiện bên trong một khung đang mở, hàm của ta đi tiếp, nên nó không bao giờ báo cáo điểm bắt đầu nằm bên trong.
:::

::: answer exr:f6-08-another-start
Với giới hạn 50 codon, chương trình đi từ 186 lên 237 khung, và số gene tìm được từ 62 lên 65. Với 100 codon, nó đi từ 67 lên 83 khung, và từ 47 lên 49 gene. Vậy ba gene có giá là 48 khung giả, và hai gene có giá là 14. Chương trình là `c08sol3`.
:::

::: hint exr:f6-08-another-start
Hãy viết `case "ATG", "GTG":` và mở khung khi `start` bằng -1. Để so với bản ghi, hãy dùng vị trí của codon dừng chứ không phải của codon mở đầu: codon dừng thì chắc chắn, còn codon mở đầu là một phỏng đoán. Với mạch kia, chữ cái cuối của khung có chỉ số kết thúc `end` là chữ cái thứ `len(dna) - end + 1` của tệp.
:::

::: answer exr:f6-08-two-in-one-file
`readFasta` của ta nối mọi chữ cái thành một văn bản và chỉ giữ cái tên cuối cùng, mà không báo gì. Chương trình `c08sol2` có một phiên bản cho nhiều trình tự. Từ một tệp có `>one`, `ATG`, `CA`, `>two` và `GG`, nó in `one 5` và `two 2`.
:::

::: hint exr:f6-08-two-in-one-file
Mỗi dòng có `>` thêm một struct mới vào slice. Mỗi dòng khác thêm các chữ cái của nó vào struct cuối cùng, có chỉ số `len(all)-1`. Khi có chữ cái đến mà slice còn trống, hãy trả về một lỗi.
:::

::: answer exr:f6-08-taste-of-a-gene
CTG 62 lần, CTC và CTT mỗi codon 7 lần, TTA và TTG mỗi codon một lần, và CTA không lần nào. Các codon TTA và CTA đứng đối diện các codon dừng TAA và TAG. Codon thứ ba cần đếm là TCA, của serine, đứng đối diện codon dừng TGA.
:::

::: hint exr:f6-08-taste-of-a-gene
Hãy cắt gene ra khỏi văn bản bằng một slice, và để ý chỉ số của chữ cái đầu tiên. Hãy dùng một map từ codon đến số đếm, như bạn đã làm với các loài. Sau đó hãy viết trình tự bổ sung đảo ngược của từng codon trong ba codon dừng.
:::
