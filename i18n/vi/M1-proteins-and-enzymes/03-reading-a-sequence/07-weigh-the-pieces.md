---
title: Cân các mảnh
source: content/M1-proteins-and-enzymes/03-reading-a-sequence/07-weigh-the-pieces.md
source_hash: "2584ae30"
translator: agent:m1-ch03
reviewed_by: ""
---

Hãy trở lại bản gel có vạch lysozyme. Ngày nay một nhà hoá học dùng dao nhỏ cắt vạch xanh ra, cho trypsin ngấm vào mẩu gel, rồi đưa các mảnh thoát ra vào một máy khối phổ. Hôm sau màn hình hiện một dãy vạch sắc nét. Không có dải vàng và không có vết nào. Có các khối lượng, và các khối lượng cho ra thứ tự.

## Một cái thang khối lượng

Tập F3 kể [[mass-spectrometry|khối phổ]] cân các phân tử dưới dạng ion như thế nào: nó tìm khối lượng $m$ chia cho số điện tích $z$. Một protein quá lớn và quá dính để đun thành khí. Nhưng nó có thể bay ra từ một làn bụi mịn gồm những giọt tích điện, điều mà John Fenn và các đồng nghiệp cho thấy với cả những protein nguyên vẹn [@fenn1989].

Để đọc một trình tự, máy cân hai lần. Lần đầu nó cân mọi mảnh do trypsin cắt và chọn các ion của một khối lượng duy nhất. Những ion này đâm vào một chất khí loãng, và phần lớn gãy ở một liên kết peptide. Không phải ion nào cũng gãy ở cùng một liên kết. Rồi các mảnh vỡ được cân. Năm 1986 Donald Hunt và các đồng nghiệp đọc các mảnh của một protein lớn trong máu theo cách này. Có đến 10 đến 15 mảnh khác nhau vào máy cùng lúc, và máy chọn được từng mảnh một [@hunt1986].

Những mảnh vỡ còn giữ đầu carboxyl tạo thành một cái thang: một gốc, hai gốc, ba gốc và cứ thế. Bước từ bậc này lên bậc sau là khối lượng của một gốc. Vậy hãy đọc các bước.

::: example ex:m1-03-mass-ladder (Đọc một mảnh của lysozyme)
Trypsin cắt lysozyme của gà mái thành 18 mảnh. Với một mảnh trong số đó, chúng tôi đã *tính* các mảnh vỡ còn giữ đầu carboxyl. @fig:m1-03-mass-ladder vẽ chúng thành các vạch. Mỗi ion có một điện tích.

| Bậc | $m/z$ | Bước từ bậc trước | Gốc |
| --- | --- | --- | --- |
| 1 | 175,12 | bậc đầu tiên | R |
| 2 | 338,18 | 163,06 | Y |
| 3 | 452,22 | 114,04 | N |
| 4 | 567,25 | 115,03 | D |
| 5 | 680,34 | 113,08 | L hoặc I |
| 6 | 737,36 | 57,02 | G |
| 7 | 874,42 | 137,06 | H |

*Bậc đầu tiên* là cả một amino acid cùng một proton thêm vào. Đó là một gốc arginine, 156,10, cộng nước, 18,01, cộng một proton, 1,01. Tổng là 175,12. Điều này khớp với quy tắc của trypsin, enzyme để lại R hoặc K ở cuối.

*Các bước* là khối lượng của các gốc trong một bảng. Cái thang lớn dần về phía đầu amino, nên bạn đọc nó ngược lại. Mảnh ấy là H-G-(L hoặc I)-D-N-Y-R.

*L hay I?* Leucine và isoleucine có cùng các nguyên tử nên có cùng khối lượng. Cái thang không phân biệt được chúng. Trình tự đã biết của lysozyme có HGLDNYR ở các gốc 15 đến 21 [@uniprotlysozymehen].
:::

::: figure fig:m1-03-mass-ladder {fig=m1-03-mass-ladder width=1 alt="Một đồ thị với m trên z từ 100 đến 900 trên trục ngang. Bảy vạch đứng cao bằng nhau nằm ở 175,12, 338,18, 452,22, 567,25, 680,34, 737,36 và 874,42. Giữa các vạch cạnh nhau có những mũi tên với các chữ Y, N, D, L/I, G và H. Vạch đầu tiên mang chữ R. Phía trên đồ thị là mảnh ấy với bảy hạt H, G, L, D, N, Y, R."}
Cái thang của mảnh HGLDNYR từ lysozyme của gà mái. Các khối lượng là số tính, không phải số đo, và mọi vạch được vẽ cao bằng nhau. Trong một phổ thật, một số bậc yếu hoặc thiếu, và có những mảnh vỡ khác nằm xen giữa.
:::

Một số bước rất sát nhau. Asparagine là 114,04 và aspartic acid là 115,03. Leucine là 113,08. Lysine và glutamine chỉ khác nhau 0,036. Một máy tốt tách được chúng, còn một máy kém thì không.

## Vì sao phần lớn trình tự không được đọc theo cách này

Máy tính đọc nhanh hơn nếu nó biết các lựa chọn. Hãy lấy trình tự của mọi protein của gà, cắt từng trình tự trên giấy theo quy tắc của trypsin, và tính mọi cái thang. Rồi hỏi cái thang tính được nào khớp nhất với cái thang đo được. Cách tìm này là cách thường dùng từ những năm 1990 [@yates2026]. Nó có thể gọi tên hàng nghìn protein trong một mẫu tế bào [@aebersold2016].

Các trình tự trong danh sách từ đâu mà có? Phần lớn chưa bao giờ được đọc từ một protein. Chúng được đọc từ DNA, thứ dễ đọc hơn nhiều, rồi dịch bằng mã của gene.

Có còn phải nhìn vào chính protein không? Có, vì gene không kể hết về phân tử hoàn chỉnh. Gene insulin của người viết ra một chuỗi 110 gốc. Tế bào cắt bỏ 24 gốc ở đầu và lấy đi một phần ở giữa, và 51 gốc còn lại [@uniprotinsulinhuman]. Gene của lysozyme không cho thấy những cysteine nào nối với nhau. Nó không cho thấy một phosphate hay một đường được thêm vào sau, cũng không cho thấy điều đó xảy ra ở bao nhiêu phân tử. Mỗi dạng hoàn chỉnh với những chỗ cắt và những phần thêm của riêng nó gọi là một proteoform [@smithkelleher2013]. Một tế bào người làm ra bao nhiêu proteoform là câu hỏi còn bỏ ngỏ.

::: compare cmp:m1-03-ways-to-read (Bốn cách đọc)
| | Nhãn vàng và chỗ gối nhau | Phân cắt Edman | Khối lượng | Từ gene |
| --- | --- | --- | --- | --- |
| Đọc | gốc đầu của mỗi mảnh | một gốc ở mỗi vòng | các bước giữa những mảnh vỡ | mã trong DNA |
| Giới hạn của một lượt | một gốc | khoảng 60 gốc | một mảnh ngắn | không có, với một protein |
| Tìm ra chỗ cắt và phần thêm | một số | đầu tự do hay bị chặn | có, nhờ khối lượng của chúng | không |
| Không nói được | thứ tự trong phần còn lại | những gì ở xa đầu chuỗi | L với I | tế bào làm gì sau đó |
:::

::: check chk:m1-03-extra-eighty
Một mảnh của một protein có cái thang đúng như chờ đợi cho đến bậc 3. Từ bậc 4 trở đi, mỗi vạch cao hơn số tính được 79,97. Một nhóm phosphate thay cho một hydrogen thêm đúng khối lượng này. Phosphate ở đâu?
:::

::: check chk:m1-03-short-ladder
Một cái thang có các vạch 147,11, 244,17 và 345,21. Các gốc có khối lượng K 128,09, P 97,05, T 101,05, V 99,07. Ba gốc cuối của mảnh ấy là gì, theo đúng thứ tự?
:::
