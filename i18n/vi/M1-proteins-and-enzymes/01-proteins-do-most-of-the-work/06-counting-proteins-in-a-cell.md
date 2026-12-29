---
title: Đếm protein trong một tế bào
source: content/M1-proteins-and-enzymes/01-proteins-do-most-of-the-work/06-counting-proteins-in-a-cell.md
source_hash: "85555bc7"
translator: agent:m1-ch01
reviewed_by: ""
---

Một giọt máu \qty{0.05}{ml} chứa khoảng 250 triệu hồng cầu. Hãy lấy một tế bào trong đó. Nó đã bỏ nhân và phần lớn các bộ phận khác, và nó chứa đầy một protein. Trong nó có bao nhiêu phân tử haemoglobin?

Bạn có đủ những gì cần dùng. Một hồng cầu có thể tích khoảng \qty{100}{\micro m^3} [@sender2016]. Trong một lít phần bên trong của nó có khoảng 330 gam haemoglobin [@erickson2009].

::: estimate est:m1-01-haemoglobin-in-a-cell (Trong một hồng cầu có bao nhiêu haemoglobin?)
Thể tích là \qty{100}{\micro m^3}, tức \qty{1e-13}{L}. Vậy khối lượng haemoglobin là
$$ \qty{330}{g/L} \times \qty{1e-13}{L} = \qty{3.3e-11}{g}. $$
Với \qty{64500}{g/mol}, số phân tử là
$$ N = \frac{\qty{3.3e-11}{g}}{\qty{64500}{g/mol}} \times \const{N_A} = 3.1 \times 10^{8}. $$
Đó là 310 triệu, và mỗi phân tử có thể mang bốn phân tử oxygen.
:::

Trong Tập C1 bạn đã đếm tất cả protein của một vi khuẩn và được khoảng ba triệu (@est:protein-count). Hồng cầu có số lượng nhiều gấp một trăm lần, mà chỉ của một loại. Vậy câu hỏi tiếp theo không phải là một tế bào có bao nhiêu protein. Đó là nó có bao nhiêu protein của *mỗi loại*.

::: definition def:m1-01-copy-number (Số bản của protein) {lean="none: a name for a count, not a statement of mathematics"}
**Số bản của protein** trong một tế bào là số phân tử của protein ấy trong tế bào đó. Nó thuộc về một loại protein, một loại tế bào và một trạng thái của tế bào. Với một protein gồm nhiều chuỗi, hãy nói rõ bạn đếm số chuỗi hay đếm số phân tử nguyên vẹn.
:::

## Từ vài bản đến một trăm triệu

Các số bản trong một tế bào không nằm gần nhau. @fig:m1-01-copies đặt vài số lên một thang mà mỗi bậc gấp mười lần bậc trước.

::: figure fig:m1-01-copies {fig=m1-01-copies width=1 alt="Một thang số bản trong mỗi tế bào từ 1 đến một nghìn triệu, mỗi bậc gấp mười lần bậc trước. Hai thanh ngang cho thấy các khoảng: protein của nấm men bánh mì từ dưới 50 đến trên một triệu; protein của một dòng tế bào người từ khoảng 1 đến 20 triệu. Một điểm cho thấy haemoglobin trong một hồng cầu ở 310 triệu. Một điểm thứ hai, ở 3 triệu, đánh dấu tất cả protein của một tế bào E. coli cộng lại."}
Số bản của một protein trong một tế bào, trên thang gấp mười. Các thanh đi từ protein hiếm nhất đến protein nhiều nhất đã đếm được. Nấm men: [@ghaemmaghami2003]. Dòng tế bào người U2OS: [@beck2011]. Điểm rỗng dùng để so sánh: mọi phân tử protein của một tế bào *E. coli* cộng lại [@milo2013].
:::

Một protein có một triệu bản thường giữ hình dạng cho tế bào, làm ra những protein khác, hoặc xử lí đường với lượng lớn. Một protein bật tắt một gene chỉ có vài chỗ trên DNA để đến, và một số ít bản là đủ cho việc đó.

::: example ex:m1-01-one-copy-concentration (Một bản là nhiều hay ít?)
Nồng độ của một protein có một bản trong một vi khuẩn là bao nhiêu? Tế bào có thể tích \qty{1}{\micro m^3}, tức \qty{1e-15}{L}. Một phân tử là $1/N_\mathrm{A} = \qty{1.7e-24}{mol}$. Vậy
$$ c = \frac{\qty{1.7e-24}{mol}}{\qty{1e-15}{L}} = \qty{1.7e-9}{mol/L}. $$
Đó là 1,7 nanomol trong một lít. Hãy mang theo con số này, vì nó đổi ngay số bản thành nồng độ. Một nghìn bản trong tế bào này là 1,7 micromol trong một lít.

Trong một tế bào người \qty{4000}{\micro m^3}, cũng một bản ấy loãng hơn 4 000 lần. Vậy số bản nói được ít điều khi bạn chưa biết kích thước của tế bào.
:::

## Làm sao đếm một thứ mà bạn không nhìn thấy?

::: evidence ev:m1-01-yeast-census (Một tế bào nấm men có bao nhiêu bản của mỗi protein?)
*Câu hỏi.* Một tế bào nấm men bánh mì đang lớn làm ra những protein nào, và bao nhiêu bản của mỗi loại?

*Phương pháp.* Sina Ghaemmaghami và cộng sự tạo ra hàng nghìn chủng nấm men. Trong mỗi chủng, một gene nhận cùng một đoạn thêm ngắn ở cuối, nên protein của nó mang cùng một cái thẻ. Khi đó một kháng thể giữ lấy cái thẻ sẽ tìm được từng protein trong số ấy, mỗi lần một chủng [@ghaemmaghami2003].

*Đối chứng.* Cái thẻ giống nhau ở mọi protein. Vì vậy một tín hiệu mạnh hơn có nghĩa là nhiều bản hơn, chứ không phải là một kháng thể tốt hơn. Mỗi gene vẫn ở đúng chỗ của nó với các công tắc của nó, nên tế bào làm ra protein như khi không có thẻ.

*Kết quả.* Khoảng 80 phần trăm các protein có thể thấy được trong những tế bào lớn lên với thức ăn dồi dào. Số bản đi từ dưới 50 đến hơn một triệu trong một tế bào.

*Loại trừ.* Rằng một tế bào làm ra mọi protein của nó với lượng như nhau. Loại nhiều nhất có số bản gấp hơn hai mươi nghìn lần loại hiếm nhất.

*Còn bỏ ngỏ.* Một cái thẻ có thể làm thay đổi thời gian tồn tại của một protein, và một protein không thấy được có thể vắng mặt hoặc chỉ là hiếm. Các con số lại là trung bình trên hàng triệu tế bào. Hai tế bào chị em có thể khác nhau.
:::

Cách thứ hai không cần thẻ. Cắt mọi protein của các tế bào thành những mảnh ngắn, cân các mảnh trong một máy khối phổ, và so tín hiệu của chúng với tín hiệu của những lượng đã biết. Chương 3, Đọc một trình tự, cho thấy phép cân ấy làm thế nào. Martin Beck và cộng sự đã làm điều này với một dòng tế bào người nuôi trong đĩa. Họ tìm thấy khoảng 10 000 loại protein, và số bản lên đến 20 triệu, trải qua bảy bậc gấp mười [@beck2011].

Một con người có thể làm ra bao nhiêu loại? Năm 2023 một dự án lớn liệt kê 19 750 protein được dự đoán, và 18 407 trong số đó đã được thấy ở dạng protein, tức 93 phần trăm [@omenn2023]. Số còn lại có thể là hiếm, hoặc chỉ được làm ra trong một thời gian ngắn, hoặc không hề được làm ra.

## Một tế bào dùng protein vào việc gì

Hãy đếm theo khối lượng chứ không theo số bản, và bạn thấy vật liệu xây dựng đi về đâu. Trong các tế bào *E. coli* và nấm men lớn nhanh, các protein của ribosome chiếm 10 đến 20 phần trăm toàn bộ protein. Trong các dòng tế bào người chúng ở dưới 5 phần trăm. Các enzyme tháo rời đường để lấy năng lượng chiếm 17 phần trăm ở nấm men. Những sợi chống đỡ tế bào chiếm hơn 15 phần trăm ở một dòng tế bào người [@liebermeister2014].

Một tế bào nhân đôi trong hai mươi phút cần nhiều cỗ máy làm ra protein. Một tế bào lớn chậm có thể dành nhiều hơn cho những việc khác. Vậy danh sách số bản giống như sổ chi tiêu của một gia đình: nó cho bạn biết tế bào sống ra sao.

::: check chk:m1-01-thousand-copies
Một protein có 3 000 bản trong một tế bào *E. coli* thể tích \qty{1}{\micro m^3}. Nồng độ của nó là bao nhiêu? Nó chiếm phần nào trong ba triệu protein của tế bào?
:::

::: check chk:m1-01-not-seen
Trong cuộc điều tra ở nấm men, một protein không cho tín hiệu. Hãy nêu ba cách giải thích.
:::
