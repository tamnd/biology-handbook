---
title: Sự sống chỉ biết qua trình tự
source: content/B1-microbiology/10-three-domains-of-life/05-life-known-only-from-sequence.md
source_hash: "8ad3466f"
translator: agent:b1-ch10
reviewed_by: ""
---

Rót đầy một cốc nước xanh từ giữa biển Sargasso, xa mọi bờ. Trông nó trống không. Một giọt trên đĩa có thức ăn cho vài khuẩn lạc, nhưng đếm dưới kính hiển vi thì thấy nhiều gấp hàng trăm lần tế bào. Chương 7 gọi chúng là [[unculturable-majority|số đông chưa nuôi được]]. Chúng là ai?

Năm 1990 Stephen Giovannoni và cộng sự không thử nuôi chúng. Họ giữ các tế bào lại trên một màng lọc, phá vỡ chúng, và sao chép một gene từ hỗn hợp: gene của RNA ribosome 16S. Rồi họ đọc các bản sao. Họ tìm thấy một nhóm vi khuẩn chưa ai biết, và gọi nó là SAR11, theo tên vùng biển [@giovannoni1990]. Cái cây có thêm một nhánh mang một con số mà không có khuôn mặt.

Nếu một sợi RNA cho biết chủ của nó là ai, thì bạn không cần người chủ. Bạn cần cái sợi.

## Một cái tên cho một nhánh, một khuôn mặt cho một cái tên

Hai năm sau, cũng bằng cách ấy, Edward DeLong tìm thấy vi khuẩn cổ trong nước mát ven bờ, xa các hồ muối và suối nóng. Đến 2 phần trăm RNA ribosome ở đó là của chúng [@delong1992].

Nhưng một nhánh chữ cái có phải là một sinh vật không? Một bản sao trong ống nghiệm có thể là một tai nạn, ghép từ các mảnh của hai gene. Phép kiểm tra là tìm cho ra tế bào.

::: evidence ev:b1-10-sar11 (Các chữ cái SAR11 có thuộc về một tế bào sống không?)
*Câu hỏi.* Suốt mười hai năm SAR11 chỉ được biết qua các gene trong nước biển, và không chủng nuôi nào có nó. Có một tế bào mang những chữ cái ấy không?

*Phương pháp.* Michael Rappé và cộng sự pha loãng nước biển cho đến khi mỗi giếng nhỏ nhận khoảng một hay vài tế bào. Họ không cho chúng nước nuôi giàu chất, mà chỉ cho một chất lỏng gần như không có thức ăn. Rồi họ chờ và xem có gì sinh trưởng không [@rappe2002].

*Đối chứng.* Gene 16S của mỗi chủng nuôi được đọc và so sánh với các gene từ biển.

*Kết quả.* Mười tám chủng nuôi có các chữ cái của SAR11, và mười một chủng giữ được. Các tế bào rất nhỏ, khoảng 0,01 micrômét khối, bằng một phần trăm một khối lập phương có cạnh một micrômét.

*Loại trừ.* Rằng SAR11 là một tai nạn của việc sao chép, và rằng những tế bào như thế hoàn toàn không sống được trong phòng thí nghiệm.

*Còn bỏ ngỏ.* Phần lớn các nhánh biết qua chữ cái vẫn chưa có chủng nuôi nào.
:::

Nhóm này chiếm khoảng một phần tư mọi gene RNA ribosome tìm thấy trong nước biển, 26 phần trăm theo các phép đếm thời ấy [@rappe2002].

## Từ một cốc nước đến một hệ gene

Bước tiếp theo là đọc *toàn bộ* DNA trong nước.

::: definition def:b1-10-metagenomics (Metagenomics) {lean="none: the name of a method"}
**Metagenomics** là việc đọc DNA của mọi tế bào trong một mẫu cùng một lúc, mà không nuôi tế bào nào.
:::

Lấy một nghìn cuốn sách khác nhau, vài cuốn có nhiều bản, vài cuốn chỉ có một. Xé tất cả thành những dải một dòng, và trộn lên. Bây giờ hãy trả lại các cuốn sách. @fig:b1-10-water-to-genome cho thấy người ta làm thế nào.

::: mechanism mech:b1-10-water-to-genome (Một hệ gene đi ra từ một mẫu thế nào)
1. Các tế bào được giữ lại trên một màng lọc, và DNA của chúng được lấy ra. Đó là hỗn hợp của tất cả.
2. Một cái máy đọc hàng triệu đoạn ngắn, gọi là các *đoạn đọc*, từ những chỗ do ngẫu nhiên chọn.
3. Máy tính tìm những đoạn đọc có đầu chồng lên nhau và nối chúng thành những đoạn dài hơn.
4. Nó xếp các đoạn thành nhóm. Các đoạn của một hệ gene xuất hiện với tần số như nhau, và có cùng thói quen về chữ cái, chẳng hạn tỉ lệ G và C. Một nhóm chứa gần như mọi gene mà một tế bào cần, mỗi gene một lần, được gọi là một hệ gene của mẫu.

::: figure fig:b1-10-water-to-genome {fig=b1-10-water-to-genome width=1 alt="Một dải bốn hình. Hình a: một giọt nước có ba loại tế bào, que, cầu và que cong, với ba sắc độ. Hình b: nhiều đoạn ngắn với ba sắc độ, lẫn lộn và theo mọi hướng. Hình c: những đoạn ngắn chồng lên nhau theo bậc, và dưới chúng là một đoạn dài hơn cho mỗi nhóm. Hình d: ba nhóm đoạn dài, xếp theo sắc độ, và một nhóm khép thành vòng."}
Từ một mẫu đến một hệ gene. Các sắc độ chỉ ba loại tế bào. Máy tính không thấy các sắc độ. Nó phải tìm ra các nhóm từ những chữ cái. Đây là hình vẽ.
:::
:::

Năm 2004 Gene Tyson và cộng sự làm việc này với lớp nhầy trên nước acid trong một khu mỏ. Ít loại tế bào sống ở đó. Họ thu được hai hệ gene gần như trọn vẹn và một phần của ba hệ gene khác [@tyson2004]. Cùng năm ấy Craig Venter và cộng sự tìm thấy trong nước biển Sargasso 1,045 tỉ chữ cái, mỗi chữ đếm một lần, từ ít nhất 1 800 loại tế bào [@venter2004].

::: example ex:b1-10-sargasso (Họ có được 1 800 hệ gene không?)
Chia đều các chữ cái:
$$ \frac{1.045 \times 10^{9}}{1800} = 5.8 \times 10^{5} . $$
Tức là 580 000 chữ cái cho mỗi loại. Cái que trong bùn có 1 751 377. Vậy trung bình mỗi loại có khoảng một phần ba hệ gene, còn trên thực tế là nhiều cho các loại phổ biến và vụn vặt cho các loại hiếm.

*Điều gì giúp được?* Đọc nhiều hơn. Giả sử các đoạn đọc phủ mỗi vị trí trung bình $c$ lần, và ngẫu nhiên chọn các vị trí. Khi đó một vị trí cho trước bị bỏ sót với xác suất $e^{-c}$. Với một tế bào phổ biến có $c = 8$, đó là
$$ e^{-8} = 0.000335 , $$
hay 335 chữ cái trong một hệ gene một triệu chữ. Với một tế bào hiếm có $c = 0.5$, đó là
$$ e^{-0.5} = 0.607 , $$
nên phần lớn hệ gene bị thiếu.
:::

## Những gì đi ra từ bùn

Năm 2015 Christopher Brown và cộng sự thu được 8 hệ gene trọn vẹn và 789 hệ gene sơ bộ từ một nhóm vi khuẩn trước đó hầu như không ai để ý. Nhóm này gồm hơn 35 ngành, có lẽ trên 15 phần trăm toàn bộ vi khuẩn. Các tế bào có hệ gene nhỏ và thiếu những gene để làm ra nhiều nguyên liệu của chính chúng, nên phần lớn có lẽ cần láng giềng. Vì sao người ta đã bỏ sót chúng? Gene 16S của chúng có những chữ cái khác thường, và các công cụ quen dùng để câu gene này bỏ qua nhiều loài trong số chúng [@brown2015].

Một cái cây năm 2016 cho thấy kết quả. Phần lớn các nhánh lớn của nó không có một chủng nuôi nào, và toàn bộ động vật, thực vật và nấm gộp lại là một cành nhỏ ở một bên [@hug2016]. Theo một phép đếm, khoảng 85 phần trăm bề rộng của cây vi khuẩn và vi khuẩn cổ thuộc về những nhóm chưa ai nuôi được [@hedlund2022].

## Điều mà một hệ gene không kể

Một hệ gene như thế là một khẳng định: những đoạn này đã thuộc về nhau trong một loại tế bào.

*Nó có thể bị trộn.* Một đoạn của láng giềng có thể rơi vào nhóm sai. Một lỗi như thế có thể đặt một gene của lãnh giới này vào tế bào của lãnh giới khác, và Mục 6 có một trường hợp.

*Nó cho biết gene chứ không cho biết việc làm.* Một gene để ăn đường cho thấy tế bào có thể làm gì. Nó có làm hay không, nhanh đến đâu và cùng với ai, các chữ cái không nói. Chúng cũng hầu như không cho biết tế bào trông ra sao.

Chúng ta bắt đầu với những tế bào có hình dạng mà không ai biết họ hàng. Bây giờ chúng ta có điều ngược lại.

Vì thế người ta vẫn tiếp tục tìm cách nuôi chúng. Một trong những lần thử ấy mất mười hai năm, và nó mở đầu mục tiếp theo.

::: check chk:b1-10-gene-without-cell
Bạn tìm thấy một gene 16S mới trong nước ao. Hãy nêu một điều mà giờ bạn biết về chủ của nó, và hai điều bạn không biết.
:::
