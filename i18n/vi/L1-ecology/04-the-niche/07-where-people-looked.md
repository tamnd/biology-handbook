---
title: Nơi người ta đã tìm
source: content/L1-ecology/04-the-niche/07-where-people-looked.md
source_hash: "88838707"
translator: agent:l1-ch04
reviewed_by: ""
---

Trong vườn và công viên ở miền nam Việt Nam, Campuchia và Thái Lan, bạn có thể gặp *bông lau mày trắng*, *Pycnonotus goiavier*, một con chim nâu có mảng vàng dưới đuôi. GBIF, một thư viện mở chứa các bản ghi về sinh vật, có 48 370 bản ghi về nó ở Đông Nam Á lục địa cho các năm 2005 đến 2024 [@gbifbulbul2026]. Loài chim này sống ở đâu?

Câu trả lời dễ là một bản đồ các bản ghi, như ở khung (a) của @fig:l1-04-bulbul-map. Cắt vùng này thành những ô vuông 1 độ, khoảng 110 km từ nam lên bắc, và tô mỗi ô theo số bản ghi của nó. Ô đậm nhất là ô có Bangkok, với 14 064 bản ghi. Bangkok có phải thủ đô của bông lau không?

## Một phép đếm thứ hai

Hãy hỏi thêm một con số: ô ấy có bao nhiêu bản ghi về *bất kì* loài chim nào? Trong ô có Bangkok là 1 095 718. Đó là nơi có người ngắm chim. Mười ô trong 144 ô chứa hơn một nửa số bản ghi về chim của cả vùng.

Giờ hãy chia. Trong ô Bangkok, bông lau chiếm 14 064 trong 1 095 718 bản ghi, tức 13 trong mỗi 1 000. Trong ô có Phnom Penh, nó chiếm 8 909 trong 197 386, tức 45 trong mỗi 1 000.

Số bản ghi về mọi loài chim đo xem người ta đã tìm nhiều đến đâu, gọi là [[sampling-effort>|nỗ lực lấy mẫu]]. Một bản ghi về bông lau cần hai thứ, một con bông lau và một người đi tìm. Tỉ lệ của bông lau trong mọi bản ghi về chim là cách đầu tiên để tách con người ra. Ở Tập F4 bạn đã gặp [[sampling-bias|thiên lệch lấy mẫu]]: một mẫu chạm đến một số thành viên của quần thể dễ hơn những thành viên khác. Một mẫu như thế không tốt lên nhờ lớn lên.

::: figure fig:l1-04-bulbul-map {fig=l1-04-bulbul-map width=1 alt="Ba bản đồ Đông Nam Á lục địa từ 8 đến 24 độ vĩ bắc, cắt thành các ô vuông một độ. Khung a, bản ghi về bông lau: vài ô đậm ở Thái Lan và Campuchia, nhiều ô nhạt, và không có gì ở phía bắc. Khung b, bản ghi về mọi loài chim: các ô đậm ở cả phía bắc lẫn phía nam. Khung c, đã hiệu chỉnh: các ô có chấm, nơi đã ghi nhận bông lau, phủ kín phía nam đến khoảng 20 độ vĩ bắc; các ô có dấu chéo, đã tìm đủ mà không có bông lau, phần lớn nằm ở phía bắc; và các ô xám, hầu như chưa tìm, nằm lẫn giữa chúng. Một thước tỉ lệ chỉ 500 kilômét."}
Một loài chim, ba bản đồ. (a) Bản ghi về bông lau mày trắng, 2005 đến 2024. (b) Bản ghi về mọi loài chim trong cùng các ô và các năm. (c) Ba loại ô. Bài đọc giải thích thế nào là "đủ". Chỉ vẽ những ô có ít nhất một nửa là đất liền. Số đếm từ GBIF, 29 tháng 12 năm 2026 [@gbifbulbul2026]; đường bờ biển từ Natural Earth [@naturalearth2024].
:::

## Khi nào "không có bản ghi" nghĩa là "không có ở đó"?

Năm mươi trong 144 ô đất liền không có bản ghi nào về bông lau. Chúng không giống nhau cả. Ô có Hà Nội có 25 224 bản ghi về chim và không có con bông lau mày trắng nào. Một ô ở phía đông Myanmar có 4 bản ghi về chim và cũng không có con nào. Số không thứ nhất nói được nhiều. Số không thứ hai gần như chẳng nói gì.

Ta có thể gắn một con số cho điều này. Trong các ô có bông lau, một nửa có tỉ lệ trên 2,8 trong 1 000 bản ghi về chim, và một nửa có tỉ lệ thấp hơn. Hãy lấy giá trị ở giữa này làm giá trị điển hình. Trong một ô có 4 bản ghi về chim, bạn sẽ chờ đợi $4 \times 0.0028 = 0.01$ bản ghi về bông lau. Trong ô Hà Nội bạn sẽ chờ đợi $25{,}224 \times 0.0028 = 71$, nên ở đó số không cần một lí do.

::: example ex:l1-04-chance-of-none (Tìm bao nhiêu là đủ?)
Giả sử mỗi bản ghi về chim có cùng xác suất $p = 0.0028$ là bông lau, và các bản ghi độc lập với nhau. Xác suất để một bản ghi không phải bông lau là $1 - p$. Xác suất để không bản ghi nào trong $n$ bản ghi là bông lau là
$$ (1-p)^n. $$

| Số bản ghi về chim $n$ | Số bông lau chờ đợi $np$ | Xác suất không có con nào |
| --- | --- | --- |
| 4 | 0,01 | 0,99 |
| 429 | 1,2 | 0,30 |
| 1 072 | 3,0 | 0,05 |
| 25 224 | 71 | nhỏ hơn $10^{-30}$ |

Vì thế ta gọi một ô là "đã tìm đủ" khi có thể chờ đợi ba con bông lau trong đó. Với $p$ này, cần 1 072 bản ghi.

*Giới hạn để kiểm tra.* Với $n = 1$, xác suất không có con nào là $1-p$, gần bằng 1. Một lần nhìn gần như chẳng cho bạn biết gì về một loài chim chỉ gặp một lần trong 357 bản ghi.
:::

Cả hai giả sử đều quá dễ dãi. Ở một nơi, bông lau có thể hiếm hơn tỉ lệ điển hình. Và các bản ghi không độc lập: một người ngắm chim đến cùng một đầm lầy một trăm lần sẽ gửi hàng nghìn bản ghi mà không bao giờ thấy một khu vườn. Vì thế người cẩn thận sẽ đòi hỏi hơn ba. Tập L9 làm việc này tốt hơn, bằng những lần trở lại cùng một nơi và [[detection-probability>|xác suất phát hiện]].

## Vùng ấy rộng bao nhiêu?

Giờ hãy tính diện tích theo hai cách. Khi chưa hiệu chỉnh, 94 ô có bông lau, cộng lại khoảng 1,12 triệu kilômét vuông, và mỗi ô trống được tính là "không có ở đó".

Khi đã hiệu chỉnh, 50 ô trống chia làm hai. Ở 27 ô, người ta đã tìm đủ, và không có bông lau. Ở 23 ô còn lại, với 0,26 triệu kilômét vuông, người ta hầu như chưa tìm. Vì thế câu trả lời trung thực là một khoảng: từ 1,12 triệu kilômét vuông, nếu không ô nào trong 23 ô có loài chim này, đến 1,38 triệu, nếu tất cả đều có.

Khí hậu có giúp được với 23 ô ấy không? Hãy xếp 144 ô theo nhiệt độ trung bình của tháng lạnh nhất [@nasapower2026]. Loài chim này có mặt trong cả 54 ô có tháng lạnh nhất từ 22 °C trở lên, và không có mặt ở ô nào trong 25 ô dưới 14 °C. Trong 23 ô mà hầu như chưa ai tìm, 11 ô ở dưới 14 °C. Có lẽ loài chim vắng mặt ở đó, và đầu trên của khoảng hạ xuống.

Có phải cái lạnh ngăn bông lau không? Phép đếm này không chứng tỏ điều đó. Phía bắc và phía nam còn khác nhau ở mùa khô, cây cối, các loài bông lau khác và cách con người dùng đất. Cái lạnh là một nghi can tốt, và chỉ thế thôi.

## Cùng một lỗi trong cả thư viện

Alice Hughes và cộng sự xem xét 742 triệu bản ghi về 374 900 loài. Các bản ghi đến từ chưa đầy 7 phần trăm bề mặt quả địa cầu, khi họ cắt nó thành những ô nhỏ [@hughes2021]. Một bản đồ về các loài có thể biến thành bản đồ của đường sá và thành phố.

Bạn có thể làm gì? Một chương trình vẽ bản đồ từ các bản ghi so sánh chúng với một *nền*, tức những khí hậu có sẵn để chọn. Trước đây người ta lấy nền từ những điểm ngẫu nhiên trong vùng. Steven Phillips và cộng sự lấy nền từ các bản ghi về *mọi* loài cùng nhóm, cho 226 loài. Khi đó nền mang cùng những con đường như các bản ghi, và trung bình bản đồ tốt lên với mọi phương pháp mà họ thử [@phillips2009]. Phép chia cho mọi bản ghi về chim của chúng ta là dạng đơn giản nhất của cách sửa này.

::: lab lab:l1-04-where-is-it-on-the-map (Nó ở đâu trên bản đồ?) {kind=data data=bulbul-map minutes=60}
*Câu hỏi.* Vùng của một loài trong một khu vực rộng bao nhiêu, trước hết theo các chấm, rồi sau khi hiệu chỉnh theo nơi người ta đã tìm?

*Dự đoán của bạn.* Diện tích sau hiệu chỉnh sẽ nhỏ hơn, lớn hơn hay vẫn thế? Hãy viết ra vì sao.

*Việc cần làm.* Bạn cần bảng dưới đây và một máy tính bỏ túi. Bảng có 12 trong 144 ô đất liền, và thư mục `bulbul-map` có tất cả.

1. Khi chưa hiệu chỉnh: đếm các ô có bông lau, rồi nhân với 11 800 km², diện tích trung bình của một ô.
2. Tính tỉ lệ của bông lau, theo số bản ghi trong 1 000, cho mỗi ô có nó. Xếp sáu tỉ lệ theo thứ tự và lấy trung bình của hai số ở giữa.
3. Tính xem một ô cần bao nhiêu bản ghi về chim để có thể chờ đợi ba con bông lau.
4. Ghi cho mỗi ô không có bông lau là "đã tìm đủ" hay "hầu như chưa tìm".
5. Viết diện tích thành một khoảng, từ các ô có bông lau đến các ô ấy cộng với những ô hầu như chưa tìm.

*Điều gì có thể sai.* Tỉ lệ ở giữa của bạn đến từ ít ô, nên nó khác con số 2,8 của bài đọc. Hãy thử các bước 3 đến 5 với cả hai giá trị.

*Tiếp theo.* Hãy chọn một loài thường gặp ở nước bạn. Trang của GBIF cho thấy các bản ghi về nó trên một bản đồ. Tìm một vùng có nhiều bản ghi về nhóm của nó mà không có bản ghi nào về loài của bạn. Nếu bạn ra ngoài tìm nó, hãy đi trên lối công cộng, tránh xa xe cộ và mép nước, mang nước uống để chống nóng, và về nhà khi nghe tiếng sấm. Chỉ mang về ghi chép và ảnh. Đừng bao giờ đưa vị trí chính xác của một loài hiếm lên một trang mở.
:::

| Ô (độ bắc, độ đông) | Bản ghi về chim | Bản ghi về bông lau |
| --- | --- | --- |
| 13, 100 (Bangkok) | 1 095 718 | 14 064 |
| 11, 104 (Phnom Penh) | 197 386 | 8 909 |
| 10, 106 (Thành phố Hồ Chí Minh) | 31 325 | 734 |
| 16, 102 | 112 889 | 250 |
| 18, 98 (Chiang Mai) | 324 566 | 43 |
| 19, 103 | 8 261 | 3 |
| 21, 105 (Hà Nội) | 25 224 | 0 |
| 21, 101 | 31 122 | 0 |
| 22, 103 | 12 590 | 0 |
| 13, 108 | 429 | 0 |
| 18, 105 | 680 | 0 |
| 21, 99 | 4 | 0 |

::: check chk:l1-04-lab-result
Hãy cho biết kết quả của bạn ở các bước 1 đến 5 của @lab:l1-04-where-is-it-on-the-map.
:::

::: check chk:l1-04-two-zeros
Hai ô không có bản ghi nào về một loài ếch. Ô thứ nhất có 3 bản ghi về ếch nhái các loại, ô thứ hai có 5 000. Ở cả hai ô, có người định làm đường và viết "loài ếch này không có ở đây". Bạn trả lời thế nào trong mỗi trường hợp?
:::
