---
title: Bài tập
source: content/G2-molecular-biology/13-cutting-and-joining-dna/exercises.md
source_hash: "fe6363da"
translator: agent:g2-ch13
reviewed_by: ""
---

Một sao nghĩa là một bài toán ngắn, và ba sao nghĩa là một dự án nhỏ.

::: exercise exr:g2-13-find-the-sites {level=1 kind=computation}
Đây là một mạch của một DNA thẳng ngắn, từ 5' đến 3', có 40 chữ.

ATGAATTCGGCTAAGCTTACCGGATCCATTGAATTCCAGT

EcoRI có vị trí cắt GAATTC, HindIII có AAGCTT và BamHI có GGATCC. Mỗi enzyme cắt sau chữ thứ nhất của vị trí của nó.

1. Hãy tìm mọi vị trí cắt trên giấy.
2. Chỉ cắt bằng EcoRI thì các đoạn dài bao nhiêu? Hãy đếm các chữ của mạch được in.
3. Cắt bằng cả ba enzyme thì chúng dài bao nhiêu?
4. Vì sao bạn không cần tìm trên mạch kia?
:::

::: exercise exr:g2-13-expected-sites {level=1 kind=estimation}
Hãy coi DNA như những chữ rút ngẫu nhiên, với tỉ lệ mỗi base như nhau.

1. Trung bình, các vị trí cắt của một enzyme bốn chữ, sáu chữ và tám chữ cách nhau bao xa?
2. Trong 4,6 triệu chữ của *E. coli*, bạn chờ đợi khoảng bao nhiêu vị trí mỗi loại?
3. HaeIII có vị trí cắt GGCC. Bạn chờ đợi bao nhiêu vị trí trong pBR322, có 4 361 chữ? Thật ra có 22. Trong vòng này, 53,7 phần trăm số chữ là G hoặc C. Điều này có giải thích được khoảng cách không?
:::

::: exercise exr:g2-13-a-band-between {level=1 kind=computation}
Trên một tấm gel, một đoạn 6 682 cặp base nằm cách giếng \qty{18.4}{mm} và một đoạn 4 361 cặp base cách \qty{25.2}{mm}. Một đoạn chưa biết nằm ở \qty{21.3}{mm}. (Các quãng đường đặt ra.)

1. Hãy tìm độ dài của nó bằng quy tắc ở @ex:g2-13-read-the-ruler.
2. Một người bạn nói: "21,3 gần 18,4 hơn 25,2, nên độ dài gần 6 682 hơn." Hãy kiểm tra.
:::

::: exercise exr:g2-13-four-tubes {level=1 kind=context}
Bốn sinh viên muốn nối một đoạn lạ vào một vòng. Mỗi người mắc một lỗi. Hãy nói cuối cùng mỗi người sẽ thấy gì.

1. Vòng được cắt bằng EcoRI, còn đoạn lạ bằng PstI.
2. Quên cho ligase, và hỗn hợp được làm ấm lên một chút trước khi dùng.
3. Vòng chưa hề được cắt.
4. Mọi thứ với DNA đều đúng, nhưng các tế bào được trải lên thức ăn không có kháng sinh.
:::

::: exercise exr:g2-13-from-one-ring {level=1 kind=computation}
Một micrôgam pBR322 có khoảng $2.1 \times 10^{11}$ vòng.

1. Một tế bào mang một vòng phân chia. Giả sử mỗi tế bào luôn mang một vòng. Sau bao nhiêu lần nhân đôi thì có một micrôgam vòng?
2. Thật ra một tế bào mang nhiều vòng. Cần bao nhiêu lần nhân đôi nếu mỗi tế bào mang 20 vòng?
3. Một lần nhân đôi mất \qty{30}{min}. (Con số đặt ra, và con số 20 cũng vậy.) Trong mỗi trường hợp bạn chờ bao lâu?
:::

::: exercise exr:g2-13-second-puzzle {level=2 kind=data}
Vòng pBR322 được cắt mỗi lần bằng hai enzyme. Các độ dài tính bằng cặp base, lấy từ trình tự.

| Các enzyme | Các đoạn |
| --- | --- |
| HindIII và SalI | 3 739 và 622 |
| HindIII và PstI | 3 582 và 779 |
| SalI và PstI | 2 960 và 1 401 |

1. Hãy đặt ba vị trí lên một vòng, với PstI ở đỉnh.
2. Hãy tiên đoán các đoạn khi cả ba cùng cắt.
3. Hãy so vòng của bạn với @fig:g2-13-pbr322-map. Bạn được đúng nó hay ảnh gương của nó?
:::

::: exercise exr:g2-13-map-of-a-line {level=2 kind=computation}
Một DNA *thẳng* có 10 000 cặp base. Enzyme E cho 6 500 và 3 500. Enzyme B cho 8 000 và 2 000. Cả hai cùng cắt cho 6 500, 2 000 và 1 500. (Các con số đặt ra.)

1. Hãy vẽ DNA thẳng này với cả hai vị trí.
2. Nếu bản đồ có thể có kia là đúng, cả hai enzyme sẽ cho ba đoạn nào?
3. Một đầu của DNA được đánh dấu bằng một nguyên tử phóng xạ. Bây giờ bạn có phân biệt được bản đồ với ảnh gương của nó không? Bằng cách nào?
:::

::: exercise exr:g2-13-a-loose-site {level=2 kind=derivation}
Vị trí cắt của HindII, enzyme của năm 1970, là GTYRAC. Y là C hoặc T, và R là A hoặc G.

1. Hãy viết mọi trình tự khớp với nó.
2. Trình tự nào trong đó là đối xứng?
3. Xác suất để một chỗ cho trước trong DNA ngẫu nhiên là vị trí cắt là bao nhiêu, và trung bình các vị trí cách nhau bao xa?
4. Enzyme cắt ở chính giữa. Nó để lại kiểu đầu nào?
:::

::: exercise exr:g2-13-read-the-patent {level=2 kind=data}
Hãy dùng bảng ở @ev:g2-13-one-ring.

1. Ligase làm mỗi cột thay đổi bao nhiêu lần?
2. Trong các tế bào kháng kanamycin ở hàng cuối, cứ một trăm có bao nhiêu chịu được cả tetracycline? Trong các tế bào kháng tetracycline, có bao nhiêu chịu được kanamycin? Vì sao hai tỉ lệ khác nhau nhiều như vậy?
3. Một người phê bình nói: "570 tế bào ấy mang hai vòng, như ở hàng đầu." Hãy đưa ra hai câu trả lời, một từ bảng và một từ gel.
:::

::: exercise exr:g2-13-guest-in-bla {level=2 kind=context}
Bạn đặt các đoạn lạ vào vị trí cắt PstI của pBR322 và thử năm dòng tế bào.

| Dòng | Ampicillin | Tetracycline |
| --- | --- | --- |
| 1 | sống | sống |
| 2 | chết | sống |
| 3 | chết | chết |
| 4 | sống | chết |
| 5 | chết | sống |

1. Dòng nào mang một vòng có đoạn khách?
2. Các dòng 1 và 3 mang gì?
3. Dòng 4 không hợp với kế hoạch nào. Hãy nêu một cách nó có thể đã sinh ra, và một phép kiểm tra.
4. Làm sao bạn biết đoạn khách ở dòng 2 dài bao nhiêu?
:::

::: exercise exr:g2-13-write-a-gene {level=2 kind=computation}
Chuỗi B của insulin bắt đầu bằng F, V, N, Q, H. Hãy dùng bảng mã ở Chương 7, Mã di truyền.

1. Bạn viết được năm amino acid này theo bao nhiêu cách?
2. Hãy viết một trong các cách đó thành mạch mã hoá từ 5' đến 3', có thêm ở phía trước codon mà bước 4 của @mech:g2-13-insulin cần.
3. Hãy viết mạch kia từ đầu 5' của nó.
4. Cái gì phải đứng sau codon cuối cùng của cả chuỗi?
:::

::: exercise exr:g2-13-small-share {level=2 kind=estimation}
Beta-galactosidase có 1 024 amino acid [@uniprotbgal]. Hãy lấy nó làm phần trước của protein dài, và coi mọi amino acid nặng như nhau.

1. Chuỗi A chiếm phần nào của protein dài, với một methionine ở giữa?
2. Một bồn cho 100 g protein dài. Bạn có thể được nhiều nhất bao nhiêu chuỗi A?
3. Trong những lần thử đầu, nhiều nhất 20 phần trăm các chuỗi trở thành insulin. Khi ấy có bao nhiêu chuỗi A nằm trong insulin?
4. Vì sao một phần trước ngắn hơn lại giúp nhiều đến thế?
:::

::: exercise exr:g2-13-a-library {level=3 kind=derivation}
Bạn cắt DNA của *E. coli* thành các đoạn dài trung bình 4 100, đặt chúng vào các vòng và nuôi các dòng tế bào, mỗi dòng mang một đoạn rút ngẫu nhiên. Bạn muốn một gene nhất định, và nó nằm trọn trên một đoạn.

1. Xác suất để một dòng mang đoạn này là $f = 4100/4600000$. Hãy chứng tỏ $N$ dòng cùng thiếu nó với xác suất $(1 - f)^{N}$.
2. Bạn cần bao nhiêu dòng để xác suất thiếu nó là 5 trên 100?
3. Có khoảng 1 122 đoạn khác nhau. Với đúng 1 122 dòng, xác suất bạn có đoạn mình muốn là bao nhiêu?
4. Hãy nêu một điều trong thế giới thật mà phép tính này bỏ qua.
:::

::: exercise exr:g2-13-your-own-map {level=3 kind=data}
Hãy lấy trình tự J01749 từ European Nucleotide Archive [@enapbr322], hoặc lấy nó từ thư mục `data/G2/pbr322` của sách này.

1. Hãy viết một chương trình nhỏ, hoặc dùng chức năng tìm của một trình soạn văn bản, để tìm mọi chỗ có một từ cho trước. Thử nó với GAATTC: có một chỗ.
2. Trình tự là một vòng, nhưng tệp là một đường thẳng. Bạn phải làm gì để không sót vị trí nào?
3. Hãy đếm các vị trí GGCC và liệt kê các đoạn. So với @exr:g2-13-expected-sites.
4. Hãy tìm một từ sáu chữ đối xứng và không có mặt ở đâu cả. Điều này đáng ngạc nhiên đến đâu?
:::

::: exercise exr:g2-13-who-is-missing {level=3 kind=context}
Hãy chọn một quyết định về một kĩ thuật mới trong sinh học hoặc y học còn để ngỏ hiện nay ở nước bạn hoặc thành phố của bạn.

1. Hãy viết ra ai ngồi trong phòng nơi quyết định được đưa ra. Nêu nguồn của bạn.
2. Hãy viết danh sách thứ hai: ai sẽ chịu kết quả mà không có mặt ở đó?
3. Hãy xếp năm câu hỏi về kĩ thuật ấy vào ba loại ở @sec:the-meeting-at-asilomar.
4. Hãy viết một trang gửi những người trong phòng. Đề nghị một thay đổi trong danh sách khách mời, và nêu lí do.
:::
