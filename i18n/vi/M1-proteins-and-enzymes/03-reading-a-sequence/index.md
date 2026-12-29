---
title: Đọc một trình tự
source: content/M1-proteins-and-enzymes/03-reading-a-sequence/index.md
source_hash: "6c0c3c95"
translator: agent:m1-ch03
reviewed_by: ""
---

::: figure fig:m1-03-opening-plate {fig=m1-03-opening-plate width=1 alt="Một tờ giấy lọc lớn treo trên một thanh thuỷ tinh bằng hai cái kẹp. Ở một góc có một dấu thập nhỏ, nơi một giọt đã được chấm xuống. Mười sáu vết bầu dục màu tím nhạt nằm rải trên tờ giấy ở những độ cao và khoảng cách khác nhau. Một vết nữa đã được cắt ra, và mẩu giấy nhỏ nằm cạnh tờ giấy. Bên dưới tờ giấy là hai chuỗi hạt tròn, một chuỗi 21 hạt và một chuỗi 30 hạt. Hai đường ngắn nối hai chuỗi, và đường thứ ba nối hai hạt của chuỗi ngắn hơn."}
Một tờ giấy lọc với các mảnh của một protein, và phân tử đã cho ra các mảnh ấy. Đây là hình vẽ: các vết cho thấy ý tưởng chứ không phải một tờ giấy có thật. Hai chuỗi là của insulin bò, với 21 và 30 hạt.
:::

Cambridge, khoảng năm 1950. Một tờ giấy lọc to bằng tờ báo được treo lên cho khô. Trông nó trống không. Rồi người ta phun lên nó một thuốc thử và hơ ấm, và những vết tím nhạt hiện ra, vết thì tròn, vết thì dài, có vết đi thành đôi. Mỗi vết là một đám đông những mảnh nhỏ sinh ra từ một protein. Ai đó cầm kéo và cắt một vết ra.

Protein ấy là insulin, lấy từ tuỵ của bò. Frederick Sanger và Hans Tuppy có hai trăm miligam của một nửa phân tử ấy, một nhúm nhỏ trên mặt kính đồng hồ. Hai người để nó trong acid mạnh suốt bốn ngày, ở nhiệt độ của cơ thể [@sangertuppy1951a]. Acid cắt những phân tử dài ở nhiều chỗ. Sau đó họ chấm các mảnh lên giấy, cho chúng chạy tách ra, cắt các vết, và hỏi từng vết: trong nó có những mắt xích nào, và mắt xích nào đứng đầu?

Cả phân tử insulin mất khoảng mười năm [@yates2026]. Nhiều nhà hoá học thời ấy nghĩ rằng chẳng có thứ tự chính xác nào để mà tìm. Một protein có thể là một hỗn hợp, hoặc có thể lặp lại một mẫu đơn giản, như đường viền của tấm áo len [@garciasancho2010]. Các vết trên giấy đưa ra một câu trả lời khác.

Không kính hiển vi nào của năm 1950 cho thấy các mắt xích của một phân tử như thế. Hai người có kéo, giấy, acid và lòng kiên nhẫn. **Làm sao tìm ra thứ tự các mắt xích trong một chuỗi mà bạn không nhìn thấy?**

Bạn sẽ làm việc ấy bằng ba nước đi: tinh sạch, cắt và đọc. Bạn bắt đầu với một quả trứng, vì không thể đọc một chuỗi nằm trong nồi súp của hàng trăm chuỗi khác. Rồi bạn đặt một dấu vàng lên mắt xích đầu tiên, cắt chuỗi hai lần theo hai cách khác nhau, và đặt các mảnh gối lên nhau. Tiếp theo là hai phương pháp ra đời sau: một cách gỡ từng mắt xích, và một cách cân các mảnh. Kĩ năng bạn cần là kĩ năng của người ghép lại một lá thư bị xé.

## Mục tiêu

Sau chương này bạn có thể:

- chọn một cột hạt cho một protein dựa vào điện tích, kích thước hay sự bám giữ của nó;
- tính hoạt độ riêng, hiệu suất và mức tăng độ sạch từ một bảng số, và nói một bản gel cho thấy gì và không cho thấy gì;
- tìm mắt xích đầu tiên của một chuỗi nhờ một dấu vàng, và dùng nó để đếm số chuỗi;
- ghép một trình tự từ hai bộ mảnh gối lên nhau;
- nói trình tự của insulin đã cho thấy điều gì về mọi protein, và điều gì nó không cho thấy;
- theo dõi phân cắt Edman từng bước, và tính xem nó đọc được bao xa;
- đọc một trình tự ngắn từ khối lượng của các mảnh.

## Bạn đã sẵn sàng chưa?

Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:m1-03-ready
1. Hai nhóm nào của hai amino acid tạo nên liên kết giữa chúng, và phân tử nhỏ nào rời đi? (Tập F3, Các phân tử của sự sống.)
2. Nước làm gì trong một phản ứng thuỷ phân? (Tập F3, Các phân tử của sự sống.)
3. Hai chất đi qua một cái cột. Điều gì làm một trong hai chất chậm hơn? (Tập F3, Nó là ai?)
4. Những mạch bên nào mang điện tích dương ở pH 7, và những mạch bên nào mang điện tích âm? (Chương 2, Hai mươi mạch bên.)
5. Một protein có điểm đẳng điện là 5. Điện tích của nó ở pH 9 mang dấu gì? (Chương 2, Hai mươi mạch bên.)
:::

## Bản đồ của chương

@fig:m1-03-chapter-map cho thấy lối đi. Mục 1 và 2 *tinh sạch*: chúng lấy một protein ra khỏi quả trứng và hỏi nó sạch đến đâu. Các mục 3 đến 5 *cắt và đọc* insulin bằng những phương pháp của các năm 1945 đến 1955. Mục 6 và 7 đọc *nhanh hơn*, trước hết là từng mắt xích một, sau đó là bằng khối lượng.

::: figure fig:m1-03-chapter-map {fig=m1-03-chapter-map width=1 alt="Một bản đồ có bảy ô đánh số trong ba hàng. Tinh sạch: 1 ra khỏi trứng, với hình một quả trứng, và 2 sạch tới đâu, với một bản gel. Cắt và đọc: 3 nhãn vàng, với một chuỗi có hạt đầu được đánh dấu, 4 cắt rồi gối nhau, với hai hàng thanh, và 5 một trình tự, với hai chuỗi nối với nhau. Đọc nhanh hơn: 6 từng mắt xích, với một hạt rời khỏi chuỗi, và 7 cân các mảnh, với bốn đỉnh. Các mũi tên dẫn từ hàng thứ nhất sang hàng thứ hai và từ hàng thứ hai sang hàng thứ ba."}
Lối đi qua chương. Các số là các mục. Các mũi tên cho biết bạn cần gì trước khi đi tiếp.
:::

## Tiên đoán

Hãy viết câu trả lời ra giấy trước khi đọc tiếp, và giữ tờ giấy.

1. Bạn đun một protein tinh sạch trong acid cho đến khi mọi mắt xích đều rời ra, rồi đếm từng loại. Bây giờ bạn có viết được thứ tự trong chuỗi không?
2. Một chuỗi 30 mắt xích bị cắt thành sáu mảnh, và bạn biết thứ tự bên trong mỗi mảnh. Bạn cần thêm gì để xếp sáu mảnh theo thứ tự?
3. Insulin của lợn và insulin của cừu làm cùng một việc. Trong 51 vị trí của chúng, bạn chờ đợi bao nhiêu vị trí có mắt xích khác nhau: không vị trí nào, một vài, hay phần lớn?

@sec:a-yellow-tag-on-the-first-link trả lời câu thứ nhất, @sec:cut-twice-and-overlap trả lời câu thứ hai, và @sec:one-exact-sequence trả lời câu thứ ba.
