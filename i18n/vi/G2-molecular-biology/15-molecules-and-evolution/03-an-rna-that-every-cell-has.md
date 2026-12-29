---
title: Một RNA mà tế bào nào cũng có
source: content/G2-molecular-biology/15-molecules-and-evolution/03-an-rna-that-every-cell-has.md
source_hash: "14f90228"
translator: agent:g2-ch15
reviewed_by: ""
---

Bạn sẽ hỏi phân tử nào, nếu muốn so một con chuột nhắt, một cây bèo tấm và một vi khuẩn đường ruột? Không phải haemoglobin, vì chỉ một trong ba sinh vật làm ra nó. Không phải một protein của lá. Bạn cần thứ gì đó mà cả ba đều có, làm cùng một việc trong cả ba, và cả ba đều nhận từ bố mẹ của chúng.

Tế bào nào cũng có [[ribosome]]. Trong phần nhỏ của mỗi ribosome có một [[ribosomal-rna|RNA ribosome]] dài. Ở *Escherichia coli* nó có 1 541 chữ cái và được gọi là 16S, một cái tên cho biết nó lắng nhanh tới mức nào trong máy li tâm. Ở chuột nhắt nó có 1 869 chữ cái và được gọi là 18S.

RNA này hợp với mục đích vì bốn lí do. Mọi tế bào đều có nó. Nó làm cùng một việc ở khắp nơi. Nó có rất nhiều, nên vào thời chưa đọc được gene người ta vẫn lấy được đủ. Và nó đổi chậm, vì có nhiều bạn cùng việc bám vào nó, dù tốc độ không như nhau ở mọi phần.

::: definition def:g2-15-conserved-position (Vị trí bảo tồn) {lean="none: a term of biology"}
Một **vị trí bảo tồn** là một chỗ trong trình tự mà ở đó các phân tử có họ với nhau của nhiều loài có cùng chữ cái.
:::

@fig:g2-15-aligned-stretch cho thấy một đoạn 44 chữ cái gần cuối RNA này, ở tám loại ribosome. Hãy đọc một cột từ trên xuống dưới. Nơi cả tám giống nhau, ô có màu trắng. Bây giờ hãy nhìn cột có khung, nơi một U đứng đối với một C.

::: figure fig:g2-15-aligned-stretch {fig=g2-15-aligned-stretch width=1 alt="Tám hàng, mỗi hàng 44 chữ cái, xếp hàng này dưới hàng kia: nấm men, chuột nhắt, bèo tấm, E. coli, một Bacillus, một lục lạp, một vi sinh vật tạo methane từ bùn cống và một từ bùn. Các hàng bị ngắt một lần, sau 18 chữ cái. Các cột mà cả tám chữ cái giống nhau có màu trắng, các cột khác được tô theo chữ cái. Một đoạn dài giống nhau, ACACACCGCCCGUC, nằm ở nửa dưới. Ở cột ngay trước nó, sáu hàng đầu có U và hai vi sinh vật tạo methane có C, và một cái khung đánh dấu cột này."}
Cùng một đoạn của RNA ribosome nhỏ ở tám loại ribosome. Cột có khung là U ở sinh vật nhân thực, vi khuẩn và lục lạp, và là C ở các vi sinh vật tạo methane. Bộ dữ liệu `small-subunit-rna` [@enasmallrna2026].
:::

## Đọc khi chưa có máy đọc

Ngày nay một cái máy đọc một gene như thế trong vài giờ. Đầu những năm 1970 không ai đọc được 1 500 chữ cái liền nhau. Woese dùng một phương pháp cho các mẩu ngắn, do phòng thí nghiệm của Frederick Sanger xây dựng. @fig:g2-15-cut-and-sort cho thấy các bước của nó.

::: mechanism mech:g2-15-catalogue (Từ tế bào tới một danh mục các từ)
1. **Đánh dấu.** Tế bào mọc trong môi trường có phosphorus-32 phóng xạ. Khi đó mỗi chữ cái trong RNA của chúng có cơ hội mang [[radioactive-label|nhãn]].
2. **Cắt.** RNA dài được lấy ra khỏi ribosome và trộn với một enzyme cắt sau mỗi G. Các mẩu là những từ ngắn, và từ nào cũng kết thúc bằng G.
3. **Trải ra.** Một điện trường kéo các từ đi qua một tấm giấy theo một hướng, rồi theo hướng thứ hai trong điều kiện khác. Các từ có chữ cái khác nhau dừng lại ở những chỗ khác nhau.
4. **Phim.** Tấm giấy nằm trên một tấm phim trong bóng tối. Mỗi từ để lại một đốm.
5. **Danh sách.** Các đốm được cắt ra, cắt tiếp bằng những enzyme khác, và được đọc. Danh sách mọi từ là danh mục của sinh vật này.

::: figure fig:g2-15-cut-and-sort {fig=g2-15-cut-and-sort width=1 alt="Năm khung trong một hàng. 1, đánh dấu: một bình có tế bào và những chấm nhỏ của phosphorus-32. 2, cắt: một sợi RNA dài có kéo sau mỗi chữ cái G, và các mẩu ngắn ở dưới. 3, trải ra: một tấm vuông có hai mũi tên vuông góc và các mẩu nằm ở những chỗ khác nhau. 4, phim: một tấm phim viền sẫm với một đám đốm. 5, danh sách: một tờ giấy có những từ ngắn, từ nào cũng kết thúc bằng G: AAUACG, UUCCCG, UACACACCG."}
:::
:::

Việc này chậm. Một danh mục mất ba tới bốn tuần, và các tấm giấy dài gần một mét [@fry2024; @pace2012]. Các từ được gọi là oligonucleotide, từ một chữ Hi Lạp nghĩa là "ít".

::: definition def:g2-15-oligonucleotide-catalogue (Danh mục oligonucleotide) {lean="none: a term of laboratory work"}
Một **danh mục oligonucleotide** là danh sách các mẩu ngắn mà một enzyme cắt tạo ra từ một RNA, mỗi mẩu kèm trình tự của nó.
:::

Một từ hai hay ba chữ cái thì RNA dài nào cũng có do ngẫu nhiên. Vì thế Woese và Fox chỉ đếm những từ có từ sáu chữ cái trở lên. Hai danh mục A và B giống nhau tới mức nào? Gọi $a$ là số chữ cái trong các từ của A, $b$ là số chữ cái trong các từ của B, và $c$ là số chữ cái trong những từ có ở cả hai. Khi đó
$$ S = \frac{2c}{a + b}. $$
Nếu hai danh mục như nhau thì $a = b = c$ và $S = 1$. Nếu chúng không có từ nào chung thì $S = 0$.

::: example ex:g2-15-cut-by-hand (Hai danh mục làm bằng tay)
Hãy lấy đoạn trong @fig:g2-15-aligned-stretch cho ba sinh vật, và cắt sau mỗi G. Chỉ đếm những từ có từ sáu chữ cái trở lên.

*Escherichia coli* cho AAUACG, UUCCCG, UACACACCG và UCACACCAUG. Đó là $a = 6 + 6 + 9 + 10 = 31$ chữ cái.

*Loài Bacillus* cho AAUACG, UUCCCG, UACACACCG và UCACACCACG, cũng $b = 31$ chữ cái. Ba từ là chung, với $6 + 6 + 9 = 21$ chữ cái, đó là $c$. Vậy $S$ là $2 \times 21/(31 + 31) = 0.68$.

*Vi sinh vật tạo methane từ bùn cống* cho AAUACG, UCCCUG, CUCCUUG và CACACACCG, nên $b = 6 + 6 + 7 + 9 = 28$. Nó chỉ có chung AAUACG với *Escherichia coli*. Vậy $S$ là $2 \times 6/(31 + 28) = 0.20$.

Đoạn này ngắn, nên các giá trị nhảy lung tung. Cả RNA có chừng 70 từ, và ở đó các giá trị vững hơn. Thứ tự thì vẫn như thế.
:::

Hãy nhìn lại từ cuối của vi sinh vật tạo methane: CACACACCG. Hai sinh vật kia có UACACACCG. Một chữ cái khác nhau, và trong danh mục đó là một từ khác. Cả chín chữ cái đều bị tính là không chung. Điều này làm cho phép đo sắc bén giữa những họ hàng gần và cùn đi giữa những họ hàng xa, nơi hầu như không từ nào còn nguyên.

## Tự làm

Ngày nay có thể đọc mười ba RNA trong bảng năm 1977 từ các cơ sở dữ liệu. Vì thế trong một giờ bạn làm được việc mà phòng thí nghiệm ấy phải làm nhiều tháng.

::: lab lab:g2-15-table-again (Cái bảng năm 1977, một lần nữa) {kind=data data=small-subunit-rna minutes=60 alt="Một dòng chữ cái dài được cắt sau mỗi G thành các từ, và các từ của hai sinh vật đứng trong hai cột, những từ chung được nối bằng đường kẻ."}
*Câu hỏi.* Các trình tự ngày nay có cho những phần chung mà Woese và Fox tìm thấy bằng phim không?

*Bạn cần.* Các tệp `sequences.fa` và `sab-1977.csv` của bộ dữ liệu `small-subunit-rna`, một trình soạn văn bản và một bảng tính.

*Dự đoán của bạn.* Cặp nào sẽ có chung nhiều hơn: *Escherichia coli* với loài *Bacillus*, hay *Escherichia coli* với *Methanosarcina barkeri*, một vi sinh vật trong bùn tạo ra methane?

1. Chép trình tự của *Escherichia coli* (số 4) vào trình soạn văn bản. Bỏ các dấu xuống dòng.
2. Thay mỗi G bằng một G và một dấu xuống dòng. Bây giờ mỗi dòng là một từ.
3. Dán các dòng vào một cột của bảng tính. Cạnh mỗi từ, cho bảng tính đếm số chữ cái của nó. Bỏ mọi từ có ít hơn sáu chữ cái. Từ cuối cùng của trình tự có thể thiếu G. Hãy bỏ cả nó.
4. Đếm các từ và cộng số chữ cái của chúng.
5. Làm như thế với loài *Bacillus* (số 6) và với *Methanosarcina* (số 13).
6. Tìm những từ mà hai danh sách có chung, và cộng số chữ cái của chúng. Nếu một từ có hai lần trong danh sách này và một lần trong danh sách kia, hãy đếm nó một lần.
7. Tính $S$ cho hai cặp, và so với cái bảng năm 1977.

*Đối chứng.* Lật ngược trình tự của loài *Bacillus* để nó chạy từ cuối về đầu, và làm các bước 2 tới 7 với nó. Nó có cùng các chữ cái, và theo thứ tự này nó không có lịch sử chung nào. Giá trị bạn nhận được là thứ mà ngẫu nhiên cho ra.
:::

::: check chk:g2-15-lab-numbers
Hãy ghi các số đếm của bạn từ @lab:g2-15-table-again: số từ và số chữ cái cho ba sinh vật, và $S$ cho hai cặp. Bạn cách các giá trị năm 1977 bao xa? Hãy nêu một lí do vì sao chúng không nhất thiết khớp tới chữ số cuối.
:::

::: check chk:g2-15-which-molecule
Có người đề nghị so một con chuột nhắt, một cây bèo tấm và một vi khuẩn bằng RNA của phần lớn ribosome. Nó có đáp ứng bốn đòi hỏi của mục này không? Còn beta-globin thì sao?
:::
