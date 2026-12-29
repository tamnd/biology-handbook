---
title: Hai loài
source: content/F5-mathematical-models-in-biology/09-two-species/index.md
source_hash: "8b8b85ab"
translator: agent:f5-ch09
reviewed_by: ""
---

::: figure fig:f5-09-opening-plate {fig=f5-09-opening-plate width=1 alt="Phía trên, một con thỏ trắng có bàn chân sau dài chạy trên tuyết, theo sau là một con linh miêu có chỏm lông ở tai và bàn chân rộng. Phía dưới, mỗi năm từ 1845 đến 1935 có một chấm cho số da thỏ, cao nhất 153 nghìn, và một ô vuông cho số da linh miêu, cao nhất 79 nghìn. Cả hai dãy lên xuống khoảng mười năm một lần."}
Một con linh miêu Canada và một con thỏ tuyết, là hình vẽ, cùng số da của cả hai mà người ta bán ở Canada. Mỗi dấu là một năm. Các con số được đọc từ một đồ thị in trên giấy. Dữ liệu từ [@maclulich1937].
:::

Năm 1831, người quản lí một trạm buôn ở miền bắc Ontario viết thư về London kể chuyện đói. Năm ấy hầu như không có "thỏ". Người Ojibwe sống ở đó đang chết đói. Họ câu cá cả ngày để có cái ăn và không còn thì giờ đặt bẫy thú cho Công ty Vịnh Hudson [@krebs2001].

Những con thỏ ấy là thỏ tuyết (*Lepus americanus*). Vài năm sau chúng trở lại từng đàn, rồi lại biến mất. Linh miêu Canada (*Lynx canadensis*), loài sống nhờ chúng, cũng đến rồi đi. Từ một thời sung túc đến thời sung túc tiếp theo là khoảng mười năm.

Các thư kí của công ty không nghiên cứu động vật. Họ đếm da, hết năm này đến năm khác. Từ sổ sách của họ đã ra đời một trong những đồ thị nổi tiếng nhất của sinh thái học, đồ thị ở trên.

Cái gì làm những con số như vậy lên rồi xuống? Có thể là thời tiết, một căn bệnh, hoặc những người đặt bẫy. Hoặc có thể kẻ săn và kẻ bị săn tự gây ra cho nhau, không cần gì từ bên ngoài. Hai người, mỗi người tự mình, đã tìm ra một cặp phương trình ngắn trong đó điều này xảy ra. Vậy đây là câu hỏi của chương: vì sao kẻ săn và kẻ bị săn lên rồi xuống, và cặp phương trình đơn giản nhất nói đúng phần nào của chuyện đó?

## Mục tiêu

Sau chương này bạn có thể:

- biến câu chuyện về hai loài thành các ô, các mũi tên và một cặp phương trình;
- theo dõi cả hai con số bằng tay trong vài bước, và đi một vòng trong mặt phẳng pha;
- dùng máy tính bỏ túi để kiểm tra rằng một đại lượng giữ nguyên dọc theo một lượt chạy;
- nói các trung bình thay đổi ra sao khi có người lấy đi cả kẻ săn lẫn con mồi;
- đặt một đồ thị nổi tiếng cạnh một mô hình, rồi nói chỗ nào khớp và chỗ nào không;
- đổi một giả định và nói các vòng thay đổi theo như thế nào.

## Bạn đã sẵn sàng chưa?

Nếu chưa trả lời được câu nào, hãy đọc lại chỗ được nêu tên sau câu hỏi đó.

::: check chk:f5-09-ready
1. Một con số có tốc độ thay đổi $dN/dt = 0.5 N$ mỗi năm, và bây giờ $N = 40$. Lúc này nó thay đổi nhanh bao nhiêu, và với đơn vị nào nếu $N$ đếm thỏ? (Chương 3, Tốc độ thay đổi.)
2. Trong phương trình logistic, mức tăng trên mỗi cá thể là bao nhiêu khi $N$ nhỏ, và là bao nhiêu ở $N = K$? (Chương 4, Giới hạn của tăng trưởng.)
3. Nullcline là gì, và điểm mà hai nullcline của hai biến khác nhau cắt nhau có gì đặc biệt? (Chương 5, Đường pha và mặt phẳng pha.)
4. Đạo hàm của $\ln x$ là gì, và $\ln 1$ bằng bao nhiêu? (Giáo trình giải tích đầu tiên.)
5. Một điểm bất động ổn định khác một điểm không ổn định ở chỗ nào? (Chương 5, Đường pha và mặt phẳng pha.)
:::

## Bản đồ của chương

@fig:f5-09-chapter-map cho thấy lối đi. Bốn chặng đầu dựng cặp phương trình đơn giản nhất và hỏi xem nó nói gì. Chặng tiếp theo thử nó với loài thỏ. Hai chặng bài học cuối thay đổi nó.

::: figure fig:f5-09-chapter-map {fig=f5-09-chapter-map width=0.9 alt="Một lối đi có chín chặng xếp thành hai hàng, mỗi chặng có một hình nhỏ: một con cá mập, hai ô có mũi tên, ba vòng tròn, một tấm lưới đánh cá, đầu một con linh miêu, một đường cong thoải dần, hai tế bào hình chiếc giày, ba hình tròn, và một tam giác cảnh báo."}
Chín chặng, theo thứ tự bạn gặp.
:::

## Dự đoán

Hãy viết câu trả lời ra giấy và giữ tờ giấy lại.

1. Trong một vùng biển có cá mập và cá nhỏ, người ta bắt cả hai. Rồi họ ngừng đánh cá trong bốn năm. Trong những năm ấy, cá mập, cá nhỏ, cả hai hay không loài nào sẽ đông hơn trước?
2. Thỏ và linh miêu đều lên xuống mười năm một lần. Loài nào có năm tốt nhất trước? Có người đem hết linh miêu đi: thỏ có thôi lên xuống không?

@sec:less-fishing-more-sharks trả lời câu đầu cho mô hình, và @sec:do-hares-and-lynx-obey trả lời câu thứ hai cho loài thỏ thật.
