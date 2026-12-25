---
title: Rút các chỗ một cách ngẫu nhiên
source: content/F4-experiments-and-statistics/05-taking-a-sample/05-drawing-places-at-random.md
source_hash: fb87e666
translator: agent:f4-ch05
reviewed_by: ""
---

Ngoài đồng các thành viên của quần thể của bạn là các chỗ, không phải các tên trong một danh sách, và bạn không thể viết ra một cái khung của mọi lá cỏ hay mọi ô đất. Nên bạn rút các chỗ thay vì các thành viên. Hãy đặt một lưới lên mặt đất, đánh số các ô, rút các ô một cách ngẫu nhiên, và đo mọi thứ bên trong mỗi ô được rút. Ô được rút gọi là một ô mẫu, và phương pháp biến lượt rút công bằng của @sec:every-member-a-known-chance thành một thứ bạn làm được với một cuộn thước và một con xúc xắc trên một bãi cỏ.

Các bước giản dị. Hãy đánh dấu hai mép của mảnh đất và đặt một cuộn thước dọc mỗi mép, sao cho mọi điểm có một cặp số, một số đọc dọc một thước và một số đọc dọc thước kia, như một tham chiếu bản đồ. Để đặt một ô mẫu, hãy rút hai số ngẫu nhiên, một cho mỗi thước, và đặt góc của ô mẫu nơi chúng gặp nhau. Lặp lại cho đến khi bạn có số ô mẫu bạn đã định. Vì hai số đến từ một lượt rút ngẫu nhiên, các ô mẫu rơi nơi ngẫu nhiên gửi chúng tới, gần lối đi và xa nó, trong các mảng dày và các mảng thưa, không nhờ chân hay mắt bạn. Rồi trong mỗi ô mẫu bạn đếm hay đo mọi thành viên, và trung bình trên các ô mẫu là ước lượng của bạn.

Hai thói quen giữ việc này công bằng. Thứ nhất, hãy cố định số ô mẫu và cỡ của chúng trước khi bắt đầu, không phải sau khi bạn thấy mặt đất, để một mảng trống không cám dỗ bạn dời ô mẫu sang một chỗ xanh hơn. Ô mẫu đáp nơi các số đặt nó, và bạn đo cái ở đó, trống hay rậm. Thứ hai, khi một ô mẫu rơi một phần ra ngoài mảnh đất hay lên một lối đi không phải một phần của quần thể, hãy quyết quy tắc cho việc ấy trước, ví dụ rút lại, và giữ theo quy tắc. Kỉ luật cũng y như kỉ luật của phân bổ ngẫu nhiên ở Chương 3: giá trị của ngẫu nhiên chỉ đến nếu bạn vâng theo nó ngay cả khi nó bất tiện.

Thời gian cần cùng sự cẩn thận như chỗ. Nếu bạn đếm ong trên một mảng cỏ ba lá, con số phụ thuộc vào giờ, vì ong bay nhiều hơn trong giữa trưa ấm. Hãy luôn đếm vào buổi trưa và bạn học về buổi trưa, không về cả ngày. Để nói về cả ngày, hãy rút các giờ đếm của bạn một cách ngẫu nhiên khắp ban ngày, như bạn đã rút các ô vuông khắp mặt đất, sao cho không giờ nào được thiên vị. Chỗ và thời gian đều là các chiều của quần thể, và một mẫu công bằng rút công bằng ở mọi chiều liên quan đến cái bạn đo.

Cùng cái lưới cho bạn một cách công bằng để so sánh hai chỗ, vốn là hình dạng của nhiều nghiên cứu ngoài đồng. Để hỏi liệu một bãi cỏ mang nhiều cúc dại hơn một bãi khác, bạn không dạo mỗi bãi cỏ và hình thành một ấn tượng. Bạn đặt một lưới lên mỗi bãi, rút cùng số ô mẫu một cách ngẫu nhiên trên mỗi bãi, đếm cúc dại trong mỗi ô mẫu, và so hai tập số đếm bằng các công cụ của Phần III. Vì cả hai mẫu được rút công bằng, một khác biệt giữa chúng là một khác biệt giữa hai bãi cỏ, không phải giữa hai lượt dạo của bạn [@ruxton2016].

::: check chk:f4-05-place-a-quadrat
Bạn muốn số trung bình ụ giun trên một mét vuông trên một sân bóng. Hãy mô tả, trong ba hay bốn bước, cách bạn sẽ đặt mười ô mẫu một mét vuông sao cho con mắt bạn không góp phần vào chỗ chúng đáp.
:::

::: check chk:f4-05-fix-in-advance
Một học sinh đặt các ô mẫu một cách ngẫu nhiên trên một đồng cỏ, nhưng khi một ô mẫu đáp lên một mảng trống, bị giẫm, cô trượt nó một bước đến mảng hoa gần nhất, vì mảng trống trông như một lỗi. Cô phạm quy tắc nào của lượt rút công bằng, và ước lượng số hoa của cô nghiêng thế nào do đó?
:::
