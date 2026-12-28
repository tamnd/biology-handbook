---
title: Phép xáo
source: content/F4-experiments-and-statistics/09-the-shuffle/index.md
source_hash: c0360e16
translator: agent:f4-ch09
reviewed_by: ""
---

::: figure fig:f4-09-opening-plate {fig=f4-09-opening-plate width=1 alt="Hai ô của cùng sáu chiều dài rễ. Ô bên trái, mang tiêu đề điều ta đã thấy, cho thấy ba rễ đối chứng là vòng tròn rỗng nằm thấp trên thang, từ mười một tới mười bảy, và ba rễ xử lí là vòng tròn đặc nằm cao trên thang, từ hai mươi tới hai mươi sáu. Một mức chấm chấm đánh dấu trung bình mỗi nhóm, mười bốn cho đối chứng và hai mươi ba cho xử lí, và một ngoặc giữa hai trung bình mang nhãn chín milimét. Ô bên phải, mang tiêu đề một lần xáo, cho thấy cùng sáu điểm ở cùng độ cao, nhưng các nhãn rỗng và đặc đã được chia lại ngẫu nhiên, nên hai điểm cao giờ rỗng và hai điểm thấp giờ đặc. Hai trung bình nhóm đã xích lại gần nhau và ngoặc giữa chúng ngắn đi, còn một milimét. Nếu phân bón không làm gì, các nhãn là của ta để tráo, và phần lớn lần tráo cho một khoảng cách nhỏ."}
Cùng sáu chiều dài rễ, hai lần. Các chiều dài được đặt ra cho chương này, và thang bắt đầu từ mười milimét. Bên trái là các rễ như thí nghiệm đã gán nhãn: ba rễ đối chứng nằm thấp, ba rễ xử lí nằm cao, và một khoảng cách chín milimét giữa hai trung bình nhóm. Bên phải cùng sáu con số giữ nguyên độ cao, nhưng các nhãn đối chứng và xử lí đã được chia lại ngẫu nhiên. Khoảng cách giữa các trung bình đã co lại. Chương này hỏi một lần chia nhãn ngẫu nhiên cho ra khoảng cách rộng bằng cái bạn đã thấy bao nhiêu lần, và lấy phép đếm đó làm phép kiểm định.
:::

Bạn đã chạy một thí nghiệm công bằng. Ba cây con được bón một loại phân và ba cây được tưới nước lã, các rễ được đo sau một tuần, và các rễ xử lí hóa ra dài hơn: trung bình hai mươi ba milimét so với mười bốn của đối chứng, một khoảng cách chín milimét. Thiết kế vững và phép đo cẩn thận. Vẫn còn một câu hỏi đứng giữa bạn và lời khẳng định rằng phân bón có tác dụng. Liệu cái may của lần bốc thăm có thể trao cho bạn một khoảng cách rộng thế này ngay cả khi phân bón chẳng làm gì cả hay không?

Câu hỏi là công bằng vì sáu cây con đã khác nhau trước khi bạn chạm vào chúng. Một số cây lẽ ra sẽ mọc rễ dài hơn cây khác dù bạn bón gì cho chúng. Khi bạn chia sáu cây con khác nhau thành hai nhóm ba cây, hai trung bình nhóm sẽ khác nhau đôi chút chỉ do cách chia, và thi thoảng cách chia sẽ đặt ba cây con có rễ dài nhất vào cùng một nhóm do ngẫu nhiên. Bạn cần biết liệu khoảng cách chín milimét là loại khoảng cách mà cách chia tự nó tạo ra, hay nó quá rộng để là như vậy.

Chương này trả lời câu hỏi bằng một phép đếm bạn có thể làm bằng tay. Đây là ý tưởng trong một câu. Nếu phân bón chẳng làm gì, thì nhãn trên mỗi cây con, xử lí hay đối chứng, là một thẻ lẽ ra có thể ngả về bên nào cũng được, nên bạn lấy sáu chiều dài rễ đã đo, chia hai thẻ ra lần nữa một cách ngẫu nhiên, và tính khoảng cách giữa các trung bình nhóm mà lần chia mới này cho ra. Làm thế với mọi cách các thẻ có thể rơi xuống, và bạn có một danh sách các khoảng cách mà riêng ngẫu nhiên tạo nên. Phần của danh sách đó rộng bằng chín milimét bạn đã thấy là câu trả lời của bạn. Phần đó là phép kiểm định. Nó được gọi là phép thử hoán vị, vì mỗi lần chia là một cách hoán vị các nhãn trên dữ liệu.

Phương pháp dựa trên một ý mộc mạc: dưới lời khẳng định rằng xử lí chẳng làm gì, các nhãn nhóm không mang thông tin, nên dữ liệu lẽ ra đã trông y hệt dưới bất kì lần xáo nào của chúng. Mọi thứ còn lại theo sau bằng phép đếm. Bạn chọn một con số để đo khoảng cách, bạn liệt kê con số ấy bằng bao nhiêu dưới mỗi lần xáo, và bạn đọc ra khoảng cách thật cực đoan tới đâu so với danh sách đó. Không bảng của một đường cong có tên, không công thức bạn phải tin suông. Bạn tự dựng thước đo từ dữ liệu trước mắt, và cái lí lẽ phơi bày suốt đường đi.

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao, nếu xử lí chẳng làm gì, các nhãn nhóm là tùy ý và dữ liệu như nhau dưới bất kì lần xáo nào của chúng;
- chọn một thống kê kiểm định cho phép so hai nhóm, và tính hiệu hai trung bình nhóm cho dữ liệu bạn đã đo;
- dựng phân bố không của thống kê đó bằng cách xáo các nhãn, làm bằng tay cho một mẫu nhỏ nơi có thể liệt kê mọi lần xáo;
- đọc một giá trị p trên phân bố không như phần của các lần xáo cực đoan ít nhất bằng kết quả thật, và phân biệt một phép đếm một phía với một phép đếm hai phía;
- nói số lần xáo đặt độ sắc của giá trị p ra sao khi mẫu quá lớn để liệt kê mọi lần xáo.

## Bạn đã sẵn sàng chưa?

Hãy trả lời năm câu hỏi này trước. Nếu một câu trả lời không đến, hãy đọc lại nơi được nêu tên sau câu hỏi. Các câu trả lời ở đầu phần lời giải.

::: check chk:f4-09-ready
1. Tính trung bình của ba số 20, 23 và 26. (Toán phổ thông.)
2. Một túi có hai mươi vé và một vé trong đó màu đỏ. Bạn rút một vé mà không nhìn. Hãy viết, dưới dạng phân số, khả năng nó là vé đỏ. (Toán phổ thông.)
3. Có bao nhiêu cách chọn ba cây con trong sáu cây để lập một nhóm? Bạn có thể liệt kê nếu không nhớ ra con số. (Toán phổ thông.)
4. Ở Chương 3 bạn đã gặp phép gán ngẫu nhiên. Vì sao bạn giao việc chia các đơn vị vào xử lí và đối chứng cho một cỗ máy ngẫu nhiên thay vì tự chọn? (Tập F4, Chương 3.)
5. Ở Chương 2 bạn đã gặp nhóm đối chứng. Nhóm đối chứng cho bạn thấy điều gì mà riêng nhóm xử lí không thể? (Tập F4, Chương 2.)
:::

## Bản đồ của chương

Lối đi qua chương nằm trong @fig:f4-09-chapter-map. Chặng đầu đặt ra cái ý mà phép kiểm định dựa vào, hai chặng sau dựng thước đo và đọc nó, và chặng cuối nói phải làm gì khi mẫu quá lớn để liệt kê mọi lần xáo.

::: figure fig:f4-09-chapter-map {fig=f4-09-chapter-map width=0.9 alt="Một lối đi với năm chặng, trái sang phải, mỗi chặng có một con số và một biểu tượng nhỏ. Một, các nhãn là tùy ý, một vòng tròn rỗng và một vòng tròn đặc với các mũi tên tráo chúng. Hai, chọn một thống kê, hai đường mức với một mũi tên hai đầu chỉ khoảng cách giữa chúng. Ba, dựng phân bố không bằng cách xáo, một chồng bài nhỏ. Bốn, đọc giá trị p, một ụ cột nhỏ với cột thấp ở xa bên phải được tô. Năm, bao nhiêu lần xáo, các điểm rải quanh một mức chấm chấm. Chặng đầu là ý tưởng, các chặng giữa dựng và đọc phép kiểm định, và chặng cuối xử lí một mẫu quá lớn để liệt kê."}
Năm chặng, theo thứ tự bạn gặp chúng. Bạn thấy vì sao các nhãn là tùy ý ở @sec:the-labels-are-arbitrary, chọn hiệu hai trung bình làm thống kê ở @sec:choose-a-statistic, dựng phân bố không bằng cách xáo ở @sec:build-the-null-by-shuffling, đọc giá trị p trên nó ở @sec:read-the-p-value, và học số lần xáo đặt độ sắc ra sao ở @sec:how-many-shuffles.
:::

## Đoán trước

Hãy viết câu trả lời của bạn cho hai câu hỏi này ra giấy trước khi đọc tiếp, và giữ tờ giấy. Một phỏng đoán sai vẫn có ích: bạn sẽ biết đúng lúc bạn đổi ý.

1. Có hai mươi cách chia sáu cây con thành một nhóm ba và một nhóm ba. Trong hai mươi cách chia đó, bạn nghĩ bao nhiêu cách cho ra một khoảng cách giữa các trung bình nhóm rộng bằng chín milimét bạn đã thấy, hoặc rộng hơn? Hãy viết một con số từ một tới hai mươi.
2. Giả sử phân bón quả thật chẳng làm gì, và bạn vẫn chạy phép kiểm định này. Trong một trăm thí nghiệm như vậy, khoảng bao nhiêu thí nghiệm sẽ trao cho bạn một khoảng cách chín milimét trở lên do cái may của lần chia? Hãy viết một con số áng chừng.

@sec:read-the-p-value trả lời câu hỏi thứ nhất, và @sec:how-many-shuffles liên quan tới câu thứ hai.
