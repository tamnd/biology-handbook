---
title: Đột biến ở mức phân tử
source: content/G2-molecular-biology/09-mutation-in-molecules/index.md
source_hash: "8b3cadae"
translator: agent:g2-ch09
reviewed_by: ""
---

::: figure fig:g2-09-opening-plate {fig=g2-09-opening-plate width=1 alt="Phía trên là mười lăm chữ của gene beta-globin từ phía 5' đến phía 3': ACT CCT GAG GAG AAG. Chữ A của GAG thứ nhất có khung đậm, và một mũi tên đi từ nó đến một chữ T. Phía dưới, tám hàng vạch mảnh với bốn màu cho thấy cả 1 608 chữ của gene. Một đường màu cam dưới các vạch đánh dấu ba exon. Hai đường mảnh nối mười lăm chữ với chỗ của chúng ở hàng thứ nhất."}
Gene beta-globin của người, từng chữ một. Mỗi vạch mảnh là một base: A xanh lam, T nâu nhạt, G xanh lục, C tím. Đường màu cam đánh dấu các exon. Chữ A trong khung ở vị trí 70 là chữ T trong gene của haemoglobin S. Trình tự lấy từ bản ghi của Ensembl [@ensembl2026].
:::

Malaysia, từ năm 2014 đến năm 2021. Một phòng xét nghiệm phân loại haemoglobin của một mẫu máu theo điện tích. Trên màn hình hiện ra hai đỉnh. Một đỉnh đứng ở vùng của haemoglobin E, loại thường gặp ở Đông Nam Á. Đỉnh kia đứng ở vùng của haemoglobin S, haemoglobin của bệnh hồng cầu hình liềm. Trong bảy năm có bốn người cho hình ảnh này [@hamzah2024].

Với mỗi người, phòng xét nghiệm đọc tiếp gene của họ. Đỉnh thứ hai không phải là haemoglobin S. Ở chỗ mà gene của haemoglobin S có codon GTG, bốn người này có GCG. Hai cách viết khác nhau một chữ. GTG đặt valine vào chuỗi, và hai bản sao của gene ấy có thể gây một bệnh nặng. GCG đặt alanine vào đó. Haemoglobin này được tìm thấy lần đầu ở thành phố Makassar trên đảo Sulawesi năm 1969, và nó mang tên G-Makassar. Nó không làm hồng cầu thành hình liềm, và người có hai bản sao của gene này có kết quả công thức máu bình thường [@hamzah2024].

Vậy có hai thay đổi ở cùng một chỗ trong một gene. Với cái máy phân loại theo điện tích, chúng trông như nhau. Một thay đổi có thể bẻ cong cả tế bào, còn thay đổi kia không làm gì mà công thức máu thấy được. Cách đó không xa, trong cùng gene ấy, việc mất một chữ khiến bản sao ấy không cho chuỗi nào dùng được.

Gene có 1 608 chữ, và @fig:g2-09-opening-plate cho thấy tất cả. Mỗi chữ có thể thành một trong ba chữ khác, hoặc bị mất. **Khi một chữ của gene thay đổi, điều gì quyết định rằng không có gì xảy ra, có một chút, hay hỏng tất cả?**

Bạn đã có mọi thứ cần cho câu trả lời. Tập G1 đã kể đột biến nảy sinh ra sao và thường đến mức nào. Các chương trước chương này đã kể một gene được chép thành bản tin thế nào, bản tin được cắt nối ra sao, và ribosome đọc nó theo từng codon như thế nào. Bây giờ bạn lấy một gene thật, đổi các chữ trong nó, và theo từng thay đổi qua mọi bước ấy. Bạn sẽ cần một cây bút chì, và đôi lúc một chút kiên nhẫn với các con số. Một số thay đổi gây bệnh. Chương này giải thích vì sao, và nó không đưa ra lời khuyên y tế nào.

## Mục tiêu

Sau chương này bạn có thể:

- tìm một chữ đã đổi trong bản ghi của một gene, và chuyển vị trí của nó trong gene thành codon rồi ngược lại;
- đọc các tên thường dùng của một thay đổi, như c.20A>T và p.Glu7Val, và nói mỗi tên đếm cái gì;
- xếp một thay đổi một chữ vào loại câm, sai nghĩa hay vô nghĩa, và đếm xem bao nhiêu trong 549 thay đổi có thể có thuộc mỗi loại;
- giải thích vì sao các ô gần nhau trong bảng mã thường giống nhau, và điều đó làm gì cho các thay đổi sai nghĩa;
- dự đoán chuỗi sau khi mất một, hai, ba hay bốn chữ;
- giải thích một thay đổi trong intron, hoặc một thay đổi "câm" trong exon, có thể làm hỏng việc cắt nối bản tin như thế nào;
- nói một thay đổi trong promoter làm gì, và vì sao chỗ của một điểm dừng sớm lại quan trọng với bản tin;
- đọc cẩn thận một dòng trong báo cáo về biến thể, và nói nó không cho biết điều gì.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:g2-09-ready
1. Một mạch mã hoá đọc là 5' GAG 3'. Mạch khuôn đọc là gì, và bản tin đọc là gì? (Chương 5, Phiên mã.)
2. Ba codon nào là điểm dừng? Codon nào mở đầu một chuỗi? (Chương 7, Mã di truyền.)
3. Hai chữ nào đứng ở đầu gần như mọi intron, và hai chữ nào ở cuối? (Chương 6, Hoàn thiện RNA.)
4. Ingram tìm thấy gì trong các peptide của haemoglobin S? (Chương 4, Gene và protein.)
5. Đột biến điểm là gì, và từ thế hệ người này sang thế hệ sau một base thay đổi thường đến mức nào? (Tập G1, Đột biến.)
:::

## Bản đồ của chương

@fig:g2-09-chapter-map cho thấy lối đi. Mục 1 mở *bản ghi* và tìm một chữ trong đó. Mục 2 và 3 ở lại trong *các codon*: trước hết một chữ bị thay, rồi một số chữ bị mất. Mục 4 và 5 đi *xung quanh* chúng, đến các chỗ cắt nối và các tín hiệu ngoài phần mã hoá. Mục 6 đem tất cả ra *dùng* với một báo cáo về một biến thể.

::: figure fig:g2-09-chapter-map {fig=g2-09-chapter-map width=1 alt="Một bản đồ có sáu ô đánh số trong bốn hàng, nối nhau bằng mũi tên từ trên xuống dưới. Bản ghi: 1 một chữ. Các codon: 2 ba kết cục và 3 mất chữ. Xung quanh: 4 chỗ cắt nối và 5 bên ngoài. Khi dùng: 6 một báo cáo. Mỗi ô có một hình vẽ nhỏ về chủ đề của nó."}
Lối đi qua chương. Các số là các mục, và các mũi tên cho biết thứ tự.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy.

1. Lấy mỗi codon chỉ một amino acid, và đổi từng chữ của nó thành từng chữ khác. Phần nào của tất cả các thay đổi ấy để nguyên amino acid: một phần mười, một phần tư, hay một nửa?
2. Một gene mất một chữ ở gần đầu. Một gene khác mất ba chữ liền nhau ở cùng chỗ. Protein nào bị hại nhiều hơn?
3. Một codon đổi từ GGT thành GGA. Cả hai đều chỉ glycine. Thay đổi này có thể gây bệnh không?

@sec:silent-missense-nonsense trả lời câu thứ nhất, @sec:lost-and-added-letters câu thứ hai, và @sec:mutations-that-break-a-splice câu thứ ba.
