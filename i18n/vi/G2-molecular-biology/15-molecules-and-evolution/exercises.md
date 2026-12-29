---
title: Bài tập
source: content/G2-molecular-biology/15-molecules-and-evolution/exercises.md
source_hash: "974d8627"
translator: agent:g2-ch15
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ. Bài nào dùng số đặt ra thì có nói rõ.

::: exercise exr:g2-15-translate-twice {level=1 kind=computation}
Một bản tin đặt ra đọc là AUG CUG UGG UGA GAG AGG UAA.

1. Hãy dịch nó bằng mã chuẩn.
2. Hãy dịch nó bằng mã của ti thể động vật có xương sống, trong đó UGA là tryptophan, AUA là methionine, còn AGA và AGG là dừng.
3. Hãy dịch nó bằng mã của *Candida albicans*, trong đó CUG là serine.
:::

::: exercise exr:g2-15-count-the-changes {level=1 kind=data}
Dùng @fig:g2-15-code-changes.

1. Bao nhiêu codon đã đổi ở đúng một bảng?
2. Bốn codon bắt đầu bằng CU đã đổi. Trong một bảng, cả bốn đổi cùng nhau. Ở đó chúng có nghĩa gì?
3. Amino acid nào có nhiều codon đã đổi ở đâu đó nhất?
:::

::: exercise exr:g2-15-cut-and-compare {level=1 kind=computation}
Đây là ba mẩu RNA đặt ra.

- A: AACUCGUACACACCGAAUUCUGCCUAAGUCAUCCGA
- B: AACUCGUACAUACCGAAUUCUGCCUAAGUCAUCCGA
- C: AACUUGUACAUACCGAAGUCUGCCUAAGUUAUCCGA

1. Hãy cắt mỗi mẩu sau mỗi G, và liệt kê những từ có từ sáu chữ cái trở lên. Bỏ mẩu cuối nếu nó không kết thúc bằng G.
2. Hãy tính $S$ cho ba cặp.
3. A và B khác nhau ở một chữ cái. Vì sao $S$ không gần 1?
:::

::: exercise exr:g2-15-too-large-too-small {level=1 kind=context}
Mỗi câu sau nói quá nhiều. Hãy viết lại để nó nói đúng điều đã được chứng tỏ.

1. "Mã di truyền giống nhau trong mọi sinh vật."
2. "Woese và Fox đã chứng minh rằng vi khuẩn cổ và sinh vật nhân thực là hai nhóm chị em."
3. "Crick đã chứng tỏ rằng mã không thể thay đổi."
4. "Tổ tiên chung cuối cùng của mọi sự sống có 355 gene."
:::

::: exercise exr:g2-15-five-microbes {level=1 kind=data}
Năm ribosome chưa biết được so với ba ribosome trong bảng. Các phần chung là đặt ra.

| Chưa biết | với nấm men | với *Escherichia coli* | với *Methanosarcina barkeri* |
| --- | --- | --- | --- |
| P | 0,07 | 0,23 | 0,09 |
| Q | 0,31 | 0,06 | 0,08 |
| R | 0,09 | 0,11 | 0,29 |
| T | 0,08 | 0,21 | 0,10 |
| U | 0,02 | 0,03 | 0,02 |

1. Hãy xếp P, Q, R và T vào ba nhóm.
2. T được lấy từ lá của một cây đậu. Nó có thể là gì?
3. Bạn nói gì về U?
:::

::: exercise exr:g2-15-word-survives {level=2 kind=derivation}
Hai RNA là con cháu của cùng một RNA. Mỗi chữ cái của cặp khác nhau với cơ hội $p$, và các chữ cái không ảnh hưởng tới nhau.

1. Hãy chứng tỏ rằng một từ có $n$ chữ cái trong danh mục này cũng được tìm thấy ở cùng chỗ trong danh mục kia với cơ hội $(1-p)^{n+1}$. Vì sao là $n + 1$ mà không phải $n$?
2. Hãy tính cơ hội này cho $n = 7$ và $p = 0.02$, $0.10$ và $0.25$.
3. Hãy dùng các số này để giải thích vì sao phép đo $S$ tốt cho họ hàng gần và kém cho họ hàng xa.
:::

::: exercise exr:g2-15-row-of-zeros {level=2 kind=data}
Khi chúng tôi làm cái bảng của @sec:three-branches-from-one-molecule từ các trình tự ngày nay, lần thử đầu cho một hàng kì lạ. *Corynebacterium diphtheriae* có phần chung giữa 0,00 và 0,036 với từng sinh vật trong mười hai sinh vật kia. Trong bảng năm 1977 nó có phần chung 0,34 với loài *Bacillus*.

1. Các trình tự bị xáo trộn cho giá trị nào? Vậy hàng ấy nói gì với bạn?
2. Trình tự đã được cắt ra từ cả một hệ gene theo số vị trí của nó. Hãy nêu một lỗi cho ra một trình tự có thật mà vẫn cho một hàng như thế.
3. Bạn sẽ thử ý tưởng của mình trong một phút bằng cách nào?
4. Vì sao có sẵn cái bảng cũ lại là điều tốt?
:::

::: exercise exr:g2-15-twelve-places {level=2 kind=estimation}
Trong một hệ gene ti thể nhỏ, một codon có ở 12 chỗ. Trong một hệ gene vi khuẩn, cũng codon ấy có ở 12 000 chỗ. Các con số là đặt ra. Giả sử ở mỗi chỗ một nghĩa mới vô hại với cơ hội 0,8.

1. Cơ hội để cả 12 chỗ chịu được thay đổi là bao nhiêu?
2. Hãy cho cơ hội của vi khuẩn dưới dạng luỹ thừa của mười.
3. Hãy so hai kết quả, và nói điều này liên quan gì tới danh sách các bảng mã đã biết.
:::

::: exercise exr:g2-15-globin-in-other-cells {level=2 kind=context}
Bản tin của beta-globin người có 15 codon CUG, ba codon AGG cho các arginine 31, 41 và 105, và không có AUA hay UGA nào. Sẽ ra cái gì nếu nó được dịch

1. trong tế bào trứng của ếch;
2. trong *Candida albicans*, nơi CUG là serine;
3. trong một ti thể của người, nơi AGG là dừng?

Với câu 2 và câu 3, hãy nói cả việc chuỗi ấy còn hoạt động được không.
:::

::: exercise exr:g2-15-places-left {level=2 kind=computation}
Beta-globin của tinh tinh, khỉ đột, thỏ, chuột nhắt, thú lông nhím mỏ ngắn, gà và ếch khác chuỗi của người ở 0, 1, 14, 29, 31, 45 và 80 trong 147 vị trí.

1. Giả sử các thay đổi của mỗi động vật rơi vào những vị trí ngẫu nhiên, và các động vật không ảnh hưởng tới nhau. Cơ hội để một vị trí cho trước thoát cả bảy là bao nhiêu?
2. Bao nhiêu vị trí sẽ giống nhau trong cả tám chuỗi?
3. Con số thật là 52. Hãy nêu hai lí do vì sao nó lớn hơn. Một trong hai không liên quan gì tới công việc của protein.
:::

::: exercise exr:g2-15-was-it-there {level=2 kind=context}
Tổ tiên chung cuối cùng của mọi sự sống có thứ này không? Hãy trả lời "có, được ủng hộ tốt", "còn ngỏ" hoặc "không có lí do để nghĩ thế", mỗi ý kèm một câu.

1. RNA vận chuyển.
2. Một cái nhân.
3. Một gene có ở mọi sinh vật nhân thực và không có ở vi khuẩn hay vi khuẩn cổ nào.
4. Một gene có ở phần lớn vi khuẩn và phần lớn vi khuẩn cổ, với một cây có một chỗ rẽ cũ giữa hai nhóm.
5. Một cái màng bằng những lipid mà vi khuẩn có ngày nay.
:::

::: exercise exr:g2-15-mud-from-a-pond {level=2 kind=context}
Trong bùn của một cái ao bạn tìm thấy một vi sinh vật mới mọc không cần không khí. Bạn muốn biết nó là vi khuẩn hay vi khuẩn cổ. Một phòng thí nghiệm được công nhận sẽ làm việc này cho bạn. Hãy viết kế hoạch.

1. Bạn yêu cầu xem phân tử nào, và so nó với cái gì?
2. Bạn yêu cầu hai đối chứng nào? Hãy nghĩ tới ống nghiệm, và tới những tế bào khác trong bùn.
3. Câu trả lời đến: nó giống *Escherichia coli* ở RNA ribosome, và vách của nó không có peptidoglycan. Bạn kết luận gì?
:::

::: exercise exr:g2-15-gene-from-end-to-end {level=2 kind=computation}
Một gene đặt ra có ba exon dài 200, 150 và 400 base và hai intron dài 300 và 900 base. Codon mở đầu bắt đầu ở vị trí 81 của bản tin. Codon dừng kết thúc ở vị trí 530 của bản tin.

1. Gene dài bao nhiêu, và bản tin không tính đuôi dài bao nhiêu?
2. Chuỗi mà ribosome làm ra có bao nhiêu gốc?
3. Codon dừng nằm trong exon nào?
4. Một đột biến lấy đi một base của exon 2. Những bước nào của @mech:g2-15-end-to-end vẫn diễn ra như trước, và bước nào đi sai?
:::

::: exercise exr:g2-15-own-catalogue {level=3 kind=data}
Hãy viết một chương trình, bằng ngôn ngữ bạn chọn, làm công việc của @lab:g2-15-table-again cho cả mười ba trình tự.

1. Hãy lập bảng gồm 78 giá trị. So nó với `sab-1977.csv`: vẽ một biểu đồ với giá trị cũ nằm ngang và giá trị mới thẳng đứng.
2. Hãy đổi quy tắc. Đếm những từ có từ bốn chữ cái trở lên, rồi chỉ những từ có từ chín trở lên. Điều gì xảy ra với các giá trị bên trong và bên ngoài các khối?
3. Hãy thêm một RNA do bạn chọn từ một cơ sở dữ liệu công khai, và đoán nhóm của nó trước khi chạy chương trình.
4. Hãy xáo trộn các chữ cái của những trình tự mười lần, và cho phần chung trung bình do ngẫu nhiên với mỗi quy tắc trong ba quy tắc.
:::

::: exercise exr:g2-15-letter-of-1978 {level=3 kind=context}
Đang là năm 1978. Bạn đã nghiên cứu vi khuẩn ba mươi năm và thấy bài báo của Woese và Fox khó mà chấp nhận.

1. Hãy viết một bức thư dài nhiều nhất 150 từ với lời phản bác tốt nhất của bạn. Nó phải khớp với mọi con số trong bảng.
2. Hãy nêu một quan sát sẽ thuyết phục được bạn, và một quan sát sẽ đánh đổ khẳng định ấy.
3. Hãy trả lời bức thư trong nhiều nhất 150 từ, bằng những sự kiện trong chương này đã được biết vào cuối năm 1977.
:::

::: exercise exr:g2-15-walk-another-gene {level=3 kind=data}
Hãy làm với một gene khác điều mà @sec:one-gene-from-end-to-end làm với beta-globin. Insulin (*INS*) hoặc lysozyme (*LYZ*) là những lựa chọn tốt.

1. Hãy tìm gene trong Ensembl. Ghi lại chiều dài của nó, các exon và intron, và chiều dài phần mã hoá. Các con số có khớp nhau không?
2. Hãy tìm protein trong UniProt. Những gốc nào bị cắt đi trước khi protein hoàn thành?
3. Hãy lấy cùng protein ấy của năm động vật khác và đếm số khác biệt. Hãy chọn các động vật trước khi nhìn.
4. Hãy đánh dấu những vị trí giống nhau trong cả sáu, và tra xem vị trí nào trong số đó làm việc.
5. Hãy viết một trang: gene ấn định điều gì, và họ hàng của nó đã dạy bạn điều gì?
:::
